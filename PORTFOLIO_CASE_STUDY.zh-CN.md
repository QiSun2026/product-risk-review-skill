# RiskFirewall AI — Product Risk Review

**Complex Instruments · Second Line**

## 问题

复杂产品审查可能在开始量化风险之前就已经失败：协议机制本身可能描述
正确，但关于客户所有权、本金保护、流动性、赎回或法律权利的产品结论
仍然缺少支持。

RiskFirewall AI — Product Risk Review 控制哪些 Claims 有资格进入可问责的
人工决策。它不是投资 memo 生成器、自动批准器、交易控制或生产 firewall。

## 工作流

`Product Reality → Evidence Gate → Break Scenarios → Exception Queue → Human Decision Record`

1. **Product Reality**：客户实际拥有什么、收益如何体现、如何退出以及
   依赖哪些主体。
2. **Evidence Gate**：每条受控陈述必须绑定同一证据范围，协议事实不能
   被升级为产品事实。
3. **Break Scenarios**：把历史事故和依赖失败转化为可证伪的审查问题，
   不捏造概率。
4. **Exception Queue**：区分支持、拦截、未知和人工判断。
5. **Human Decision Record**：严重性、风险接受、法律解释和最终签署
   保留给可问责的人类。

## 案例一 — Bybit RWA Earn / PDO

**证据环境：**公开资料外部视角审查。

**执行边界：**确定性流程；`llm_used: false`。

**已记录路由：**3 支持、6 拦截、2 未知、1 人工。

选择该案例，是因为公开资料足以支持尽调，但不足以确定内部条款和控制；
本练习检验公开证据边界，并非对 Bybit 产品或内部控制有效性的评价。
流程拦截直接基金所有权、本金保护、保证
结算及已结束推广收益等陈述；客户合同、托管、破产处置、封装执行和
内部风险接受继续保持未知或由人工负责。

这不是 Bybit 内部审查、产品批准或上线决定。

## 案例二 — Pendle Earn / sUSDe

**证据环境：**受控模拟产品条款。

**执行边界：**保留的 operator-attested 模型输出，不是
provider-attested 生产集成。

**已记录路由：**8 暂定、1 等待证据而阻断、1 人工。

该案例展示 AI 原始处理与受控报告内容如何分开。协议事实不能证明一个
模拟 Earn 客户实际拥有或收到什么；unknown 保持开放，风险与监控文本
等待语义人工复核，系统不存在自动上线动作。

模拟条款不是真实 Pendle 或交易所产品。项目没有 provider request ID、
独立人工 gold，也没有合格的 accuracy、recall、AUC 或模型风险后果结果。

## 已实现

- Claim 级证据与 Source ID contract；
- 协议事实与产品事实范围控制；
- 确定性结构闸门与异常路由；
- 同时保留 proposed claim 与 controlled statement；
- 显式 unknown 与 human-decision 路由；
- 有边界的 reverse stress 与事故 replay 问题；
- 可检测后续变更的本地哈希绑定审计追溯链；
- 英文证据保持权威的双语 Reviewer 界面；以及
- 使用 Python 标准库检查声明一致性的 Public Lite Skill。

## 未实现

- 自动产品批准、投资建议或交易动作；
- AI 设定风险偏好、阈值或后果严重性；
- 生产身份认证、高可用或独立不可变存储；
- 实时市场数据、Broker 执行或托管集成；
- 具有独立人工 gold 的 provider-attested 模型评估；或
- Bybit、Pendle 或其他 Product Risk Team 的真实采用。

## Public／Private 证据边界

本公开仓库只包含通用 Skill、检查器、示例 Ledger、文档和发布控制。
完整的 Private 案例包、原始来源快照、案例注册表、模型输出、Reviewer
记录、审计数据库、认证复核 URL 和内部 Project Ledger 均不公开。

具名案例摘要是对已提交 Private execution 的作品集披露，不能从本
Lite 仓库独立重跑，也不构成外部验证。

## 基于角色的贡献说明

- **Owner：**确定目标、风险边界、产品定位与公开决策；修正重大 Claim
  语义。
- **Managing Director / Codex：**负责规划、架构、实施、测试、文档、
  红队整改和 Git 交付。
- **Claude Strategic Reviewer：**只读战略与发布复核，不实施或修改文件。
- **Independent Red Team：**攻击证据、逻辑、数据、界面、发布和失败边界。

不公开 Reviewer 身份或 Private attribution。
