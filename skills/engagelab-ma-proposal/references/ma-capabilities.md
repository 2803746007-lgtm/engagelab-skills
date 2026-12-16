# MA 产品功能表 · 旅程节点

公开资料核对日期为 2026-11-03。本表按 EngageLab 官网公开资料整理，用户补充确认的能力边界在对应行单独标明。每行的依据只覆盖该行写明的能力。活动参数和分支文案由具体方案决定。

## 使用与核验

- **目标版本。** 以本次确认的版本为准，公开资料和历史方案不能代替能力确认。未列明、尚未确认或有歧义的能力标记具体待核实项，确认后再用于旅程；期间可继续不依赖该能力的工作。
- **数据前提。** 每个节点核对客户能否获取并上报所需事件或属性、来源系统和用户关联方式。来源明确但接入未核实时标为待确认；来源不明则改用可观测事实或移除判断。主动选择须有相应记录，不能以行为推断代替。字段缺失走未知分支，不等于否。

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
