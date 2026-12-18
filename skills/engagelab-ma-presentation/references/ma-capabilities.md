# MA 产品功能表 · 用户、触达与旅程

旅程节点资料核对日期为 2026-11-03，售前核验表资料核对日期为 2026-12-15。官网依据仅覆盖对应能力，用户补充确认的边界和本 skill 的编排约定另行标注。活动参数和分支文案由具体方案决定。

## 使用与核验

- **目标版本。** 以本次确认的版本为准，公开资料和历史方案不能代替能力确认。未列明、尚未确认或有歧义的能力标记具体待核实项，确认后再用于旅程；期间可继续不依赖该能力的工作。
- **数据前提。** 每个节点核对客户能否获取并上报所需事件或属性、来源系统和用户关联方式。来源明确但接入未核实时标为待确认；来源不明则改用可观测事实或移除判断。主动选择须有相应记录，不能以行为推断代替。字段缺失走未知分支，不等于否。

## MA 售前核验表

| 客户关心的问题 | 官网依据与能力 | 方案建议与待核实项 |
|---|---|---|
| 如何统一多渠道用户？ | [用户管理][users]说明系统按已提供的用户标识匹配或生成 EUID，可在用户档案查看设备、联系方式和互动记录。 | 用跨端记录核对账号标识、匿名转登录及换号规则。缺少可靠标识时不承诺自动合并。Customer 档案关联、业务记录去重和跨渠道消息去重分别核实匹配键及规则。 |
| 数据从哪里来？ | [产品概述][overview]说明可通过 Android、iOS、Web SDK 或 REST API 上报事件和用户数据。[属性管理][properties]区分事件、用户和设备属性。 | 区分已采集和需补报的数据。以到场为例，核对谁回传、用户与场次如何关联、何时到齐。回传未完成时不能判为缺席。 |
| 谁进入旅程？ | [旅程入口指南][audience]列出按用户属性、事件触发或分群条件选择目标人群的方式。入口组合限制见下表「开始」。 | 写明分群来源、纳入和排除条件。确认分群可用范围、刷新时点和重复进入规则，用应进入和应排除的用户分别验证。 |
| 哪些渠道可以触达？ | [触达通道][channel]列出 AppPush、WebPush、Email、SMS 和 WhatsApp，需在项目内配置并开启。 | 按行业、地区和消息用途核对渠道政策、已购范围、接收标识、授权、退订、频控和回执。按可触达性和业务规则分流，不把可触达当作用户偏好，也不假设 MA 能预测偏好。备用渠道另核实触发和防重复规则。 |
| 如何看旅程表现？ | [旅程统计 API][stats]按人次统计进入、转化、正常及提前退出等指标。[旅程分析][analysis]另列消息发送、送达和点击等指标。 | 优先展示已核实的旅程、消息和目标转化指标。重复进入按人次计，区分去重人数和消息数。按渠道核实可用指标。未经版本确认，不把留存分析列为 MA 原生报表。 |
| 如何证明业务结果？ | [旅程分析][analysis]说明同一次转化可能在多个旅程的转化窗口内分别计入。 | 到场、约见或成交以对应业务记录为准，核对回传、去重键、分母和观察期。跨旅程汇总时重新去重，评估增量时约定对照方式，不能用窗口内转化直接证明增量。 |

## 跨产品协作建议

其他产品承担主要业务目标或独立验收项时，按客户需求单独展开其职责、接入前提和验收结果。逐项核对对应产品的官方资料、目标版本及已开通范围，不从 MA 的能力推断其他产品权益或默认互通。

每处交接写明谁在什么条件下把哪些信息交给谁、接收方执行什么动作、结果由谁记录并如何回传。用同一条业务记录核验交接双方的状态及后续动作。接口或回传未确认时，标明待核实项和可行的人工衔接方式，避免把外部处理画成 MA 原生节点。

## 节点能力与边界

| 节点或模式 | 在旅程中做什么 | 配置与边界 | 依据 |
|---|---|---|---|
| 开始 | 定义受众及进入条件，引导用户进入后续路径。 | 每条旅程一个入口，无上游连接。入口类型从「用户特征」「事件」「分群」「全部用户」中选一种，不能跨类型组合。用户特征内可组合多个用户属性；事件内可组合多个事件并添加事件属性条件，事件属性不等同于用户特征。明确所选类型及对应条件或分群名称。 | [创建指南][journey]、[MA 画布][canvas]；入口类型与组合边界由用户于 2026-11-04 确认。 |
| 结束 | 停止该路径的执行，只接收上游连接。 | 结束数量的公开资料存在差异，见下方核实记录。 | [创建指南][journey]、[订阅画布截图][exits] |
| 条件分支 | 按本 skill 约定，仅根据到达节点时的属性当前值分流。 | 不判断事件，也不持续监听属性变化。依赖事件回写时核实字段及更新时机；需跟踪变化时使用可观察的更新事件，或等待后在约定时点读取最新属性。旅程中观察事件使用「等待事件」。 | 本 skill 编排约定；官网行为触发组件另见[行为触发][trigger] |
| 等待事件（Wait Event） | 从到达节点起观察目标行为；命中和超时分别走对应路径。 | 指定事件和观察时长。等待消息反应时，先在已获许可的渠道发送相关内容，再进入观察；许可通过的主路径须落实触达。等待已有业务动作的结果时，说明该动作并复用原流程，无需为等待另发消息。 | 组件及出口：[行为触发][trigger]、[订阅工作流][subscription]、[订阅画布截图][exits]；发送与观察顺序为本 skill 编排约定。 |
| 等待 · 固定时长 | 用户在此停留指定时长，到时再继续。 | 可设置分钟、小时或天。需要观察用户行为时使用「等待事件」。 | [等待指南][wait] |
| 时间窗口／可发送时间 | 让用户在允许的日期和时段进入后续消息步骤。 | 可用组织或终端用户时区。终端优先用用户属性时区，其次用 SDK 上报的设备时区。 | [创建指南][journey] |
| A/B 测试 | 将不同策略交给不同路径，比较文案、时机或渠道。 | 官网实施教程明确提到旅程测试节点。分配比例的取值限制、分组稳定性及自动判胜规则需另核实。 | [实施教程][ab]、[MA 画布][canvas] |
| AppPush 通知 | 给移动应用用户发送推送，可在内容中使用用户属性。 | 需绑定对应 App、集成 SDK 并启用通道。 | [AppPush 配置][app]、[创建指南][journey] |
| AppPush 应用内消息 | 在应用内呈现消息。 | 官网 MA 画布将 In-App Message 与通知及自定义消息分别列出。具体展示条件由对应通道配置决定。 | [MA 画布截图][shot] |
| AppPush 自定义消息 | 向 App 下发自定义消息，由客户端处理内容和展示。 | App 需实现相应的展示逻辑，节点执行不表示用户已看到卡片。 | [MA 画布截图][shot]、[自定义消息][custom] |
| WebPush 通知 | 经浏览器发送网页推送，可在旅程选择 WebPush 通道。 | 需接入网站数据源和 SDK，核对设备标识及通道可用状态。 | [WebPush 配置][web] |
| WebPush 应用内／自定义消息 | 面向网页端选择应用内消息或自定义消息。 | MA 画布分别列出这两种类型；具体平台覆盖和展示参数需按目标环境核实。 | [MA 画布截图][shot] |
| Email 模板／自定义消息 | 用户到达节点时发送邮件。画布可选模板邮件或自定义邮件。 | 先配置并启用邮件通道。需限制发送时段时使用时间窗口。 | [创建指南][journey]、[触达通道][channel]、[MA 画布截图][shot] |
| SMS | 用户到达节点时通过短信通道发送模板内容。 | 需启用通道并准备短信模板。 | [创建指南][journey]、[消息配置][msg] |
| WhatsApp | 通过已启用的 WhatsApp 通道发送消息，包括模板消息。 | 通道应先配置成功。若要依据用户回复分流，需另核实回复数据和下游判断条件。 | [消息配置][msg]、[触达通道][channel] |
| Webhook | 在旅程中发起外部请求。 | 仅在确需从外部取数且没有现成数据来源时考虑，并写清所需字段及受影响的分支；MA 能完成的动作不外包。鉴权、响应能否供下游使用或分流、失败处理均待目标版本确认。 | [旅程统计 API][stats]仅证实节点和请求统计；使用范围为本 skill 编排约定。 |

## 能力核实记录

- **画布名称差异**。本表采用 skill 的编排名称，须与目标版本的实际组件核对。永久监听、等待至某一日期等配置需要对应版本的画布依据，不能将业务备注视为独立产品节点。
- **发布结构**。《创建用户旅程》公开版本还要求至少一个消息组件。仅包含 Webhook 的方案应单独核实其发布条件。[创建指南][journey]
- **结束数量**。[创建指南][journey]写明一条旅程有一个结束组件，[官方订阅画布][exits]中可见两个 Exit。实际发布时核对目标版本的画布校验规则。

[users]: https://www.engagelab.com/zh_CN/docs/marketing-automation/console/data-management/user
[overview]: https://www.engagelab.com/zh_CN/docs/marketing-automation/Product-Overview
[properties]: https://www.engagelab.com/zh_CN/docs/marketing-automation/console/data-management/contribute
[audience]: https://www.engagelab.com/zh_CN/learning-center/ma/article/how-to-create-a-user-journey-from-scratch
[analysis]: https://www.engagelab.com/zh_CN/docs/marketing-automation/console/Journey/analysis-Journey
[journey]: https://www.engagelab.com/zh_CN/docs/marketing-automation/console/Journey/create-Journey
[canvas]: https://www.engagelab.com/zh_CN/use-cases/engagement-automation
[trigger]: https://www.engagelab.com/zh_CN/learning-center/ma/article/use-action-trigger-for-path-segmentation-based-on-user-actions
[wait]: https://www.engagelab.com/zh_CN/learning-center/ma/article/configure-wait-component-control-message-delivery-timing
[ab]: https://www.engagelab.com/blog/saas-marketing-automation
[app]: https://www.engagelab.com/zh_CN/learning-center/ma/article/engagelab-ma-apppush-channel-overview
[web]: https://www.engagelab.com/zh_CN/learning-center/ma/article/engagelab-ma-webpush-channel-overview
[channel]: https://www.engagelab.com/zh_CN/docs/marketing-automation/console/basic-settings/engage-channel
[msg]: https://www.engagelab.com/zh_CN/learning-center/ma/article/how-to-select-configure-message-components-for-different-reach-scenarios
[stats]: https://www.engagelab.com/zh_CN/docs/marketing-automation/rest-api/journey-stats
[subscription]: https://www.engagelab.com/zh_CN/workflow-template/subscription-automation
[shot]: https://img.engagelab.net/en/article/saas-marketing-automation-step5.png
[custom]: https://www.engagelab.com/zh_CN/docs/app-push/best-practices/messages-without-folding
[exits]: https://img.engagelab.net/en/workflow-template/how-to-build-subscription-automation-workflow-2.jpg
