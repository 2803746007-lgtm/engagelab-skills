# EngageLab Skills

用同一份客户资料制作两种 MA 方案。会后发给客户阅读，选**客户解决方案**。会议上投屏讲解，选**售前演示方案**。

| 选择 | 交付内容 | 需要你确认什么 |
| --- | --- | --- |
| [MA 客户解决方案](examples/ma-proposal/README.md) | 可滚动阅读的 HTML，含场景导航、旅程图和关键配置，也可只做单条旅程 | 选择场景，审核文字路径，再分阶段核对图、配置和整页 |
| [MA 售前演示方案](examples/ma-presentation/README.md) | 16:9 离线 HTML，手动翻页，页内自动演示，支持展开旅程图 | 确认业务主线，再确认逐页大纲与交互 |

点上表中的方案名称查看示例、预览图和可复制的对话。

## 安装到 Codex

使用支持 `gh skill` 的 [GitHub CLI](https://cli.github.com/)。在终端执行以下命令。已登录可跳过第二行。

```sh
gh skill install --help
gh auth login --web
gh skill install 2803746007-lgtm/engagelab-skills --all --agent codex --scope user
```

只需要其中一个时，把 `--all` 换成 `engagelab-ma-proposal` 或 `engagelab-ma-presentation`。安装后在 Codex 新对话中粘贴下方指令。如果列表没有刷新，重新打开 Codex。

## 第一次使用

把脱敏后的客户需求或会议纪要贴在指令下面。客户和行业、业务目标、现有流程与渠道、目标市场，知道多少写多少。

**会后发给客户**

```text
$engagelab-ma-proposal 请根据下方会议纪要做一份 MA 客户方案。
先推荐最值得做的场景，解释现在哪一步费力、MA 能接手什么。等我选定后再编排文字旅程。
```

**会议现场演示**

```text
$engagelab-ma-presentation 请根据下方客户需求设计一次 15 分钟的 MA 演示。
跟着同一位用户，从多端行为讲到分群、跟进和效果复盘。先给我主线和重点场景。
```

资料或产品能力未核实时，保留关键前提。成品默认放在当前项目的 `outputs/`，也可以在请求中指定目录。下载生成的 HTML 后用浏览器打开。

> 仓库和 Issue 对所有人公开。只提交可公开的示例，勿上传客户资料、会议原文、真实账号、凭证或未公开产品信息。

## 更新

用下面两条命令分别检查、安装更新。只装了一套时，保留对应名称即可。日常使用无需重新下载整个仓库。

```sh
gh skill update engagelab-ma-proposal engagelab-ma-presentation --dry-run
gh skill update engagelab-ma-proposal engagelab-ma-presentation
```

- **找不到 `gh skill`**　安装或升级 [GitHub CLI](https://cli.github.com/)，再运行 `gh skill install --help`。
- **提示缺少来源信息**　旧的手动副本或本地安装可能没有 GitHub 来源。先备份个人改动，再按[安装说明](https://cli.github.com/manual/gh_skill_install)从仓库安装。详细行为见[更新说明](https://cli.github.com/manual/gh_skill_update)。
- **之前用过旧版**　`engagelab-ma-solution` 是历史名称。安装新版后用上面两个新名称分别调用，原有副本会保留。

## 团队维护

1. 只改对应的 `skills/<名称>/`。每套 Skill 都能独立安装，通用旅程节点有变化时，同步检查两份 `references/ma-capabilities.md`。
2. 说明改动和验证方式，更新[变更记录](CHANGELOG.md)。模板改动请在浏览器核对桌面和窄屏布局。
3. 通过 Pull Request 评审。GitHub Actions 检查名称、调用提示、文档引用、HTML 锚点、旅程连线与内联脚本语法。维护者在本地可用 Python 3.9+、PyYAML 6 和 Node.js 运行 `python3 scripts/validate.py`。使用 Skill 无需运行检查脚本。

遇到问题请在 [Issues](https://github.com/2803746007-lgtm/engagelab-skills/issues) 提供 Skill 名称、脱敏输入、预期和实际结果。
