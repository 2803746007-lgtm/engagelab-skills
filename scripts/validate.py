"""从仓库根目录运行。读取本地文件，不访问外网或执行模板脚本。"""
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(ok, path, issue):
    if not ok:
        raise SystemExit(f"{path.relative_to(ROOT)}: {issue}")


def check_links(path, boundary):
    content = path.read_text(encoding="utf-8")
    for url in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", content):
        link = urlsplit(url)
        if link.scheme in {"https", "http"}:
            continue
        target = (path.parent / unquote(link.path)).resolve() if link.path else path
        require(not link.scheme and not link.netloc and boundary in target.parents
                and target.is_file(), path, f"引用不存在或越界 {url}")
        if link.fragment and target.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
            anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
            require(unquote(link.fragment) in anchors, path, f"无效锚点 {url}")
    labels = set(re.findall(r"^\[([^\]]+)\]:\s+\S+", content, re.M))
    for label in re.findall(r"\[[^\]\n]+\]\[([^\]\n]+)\]", content):
        require(label in labels, path, f"未定义的文档链接 {label}")


class Template(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.targets, self.nodes, self.edges = set(), set(), set(), set()
        self.path = path

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if "id" in attr:
            require(attr["id"] not in self.ids, self.path, f"重复 ID {attr['id']}")
            self.ids.add(attr["id"])
        for key in ("aria-controls", "aria-labelledby", "aria-describedby", "data-open"):
            self.targets.update(attr.get(key, "").split())
        if attr.get("href", "").startswith("#"):
            self.targets.add(attr["href"][1:])
        if "src" in attr or tag == "link":
            resource = attr.get("src", attr.get("href", ""))
            require(resource.startswith("data:"), self.path, "离线模板依赖外部资源")
        if "data-node" in attr:
            self.nodes.add(attr["data-node"])
        if "data-from" in attr or "data-to" in attr:
            self.edges.update((attr.get("data-from"), attr.get("data-to")))

    def check(self):
        html = self.path.read_text(encoding="utf-8")
        self.feed(html)
        self.close()
        self.targets.update(re.findall(r"url\(#([^)]+)\)", html))
        require(self.targets <= self.ids, self.path, f"缺少目标 ID {self.targets - self.ids}")
        require(self.edges <= self.nodes, self.path, f"连线缺少节点 {self.edges - self.nodes}")
        require(not re.search(r"@import\s|url\(['\"]?(?:https?:|//|file:)", html),
                self.path, "离线模板包含外部样式依赖")
        for script in re.findall(r"<script\b[^>]*>(.*?)</script>", html, re.S | re.I):
            result = subprocess.run(["node", "--check", "-"], input=script, text=True,
                                    capture_output=True)
            require(result.returncode == 0, self.path, result.stderr)


def check_skill(folder):
    manifest = folder / "SKILL.md"
    require(manifest.is_file(), folder, "缺少 SKILL.md")
    content = manifest.read_text(encoding="utf-8")
    front = re.match(r"^---\n(.*?)\n---\n", content, re.S)
    require(front, manifest, "缺少 YAML 文件头")
    meta = yaml.safe_load(front.group(1))
    name = folder.name
    require(meta.get("name") == name and len(name) <= 64
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), manifest, "名称和目录需一致")
    desc = meta.get("description")
    require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024, manifest, "描述无效")
    ui = folder / "agents/openai.yaml"
    if ui.exists():
        interface = yaml.safe_load(ui.read_text(encoding="utf-8"))["interface"]
        require(interface.get("display_name") and interface.get("short_description")
                and f"${name}" in interface.get("default_prompt", ""), ui, "请核对显示名和调用名")
    for doc in folder.rglob("*.md"):
        check_links(doc, folder)
    for path in folder.rglob("*.html"):
        Template(path).check()
    print(f"OK  {name}")


if __name__ == "__main__":
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    require(skills, ROOT, "未发现 Skill")
    for folder in skills:
        check_skill(folder)
    for doc in [*ROOT.glob("*.md"), *(ROOT / "examples").rglob("*.md")]:
        check_links(doc, ROOT)
    print("OK  repository links")
