# RiskFirewall AI — Product Risk Review

**Complex Instruments · Second Line**

[English](README.md) ·
[项目案例](PORTFOLIO_CASE_STUDY.zh-CN.md) ·
[版本哈希](https://github.com/QiSun2026/product-risk-review-skill/blob/main/RELEASE_HASHES.md)

这个项目检查复杂投资产品的 Claim 是否有范围正确、足以进入可问责人工
审查的证据。证据缺失或来自错误层级时，Ledger 会明确保留缺口，而不是把
Claim 当成已经成立。

公开仓库将这套控制打包为可安装的 **Public Lite Skill**。为保持兼容，
技术调用名仍为 `$product-risk-review-lite`；Private 实施与历史项目名仍为
`Product Risk Review Copilot`。

**从这里开始：**阅读[项目案例](PORTFOLIO_CASE_STUDY.zh-CN.md)，或使用
[内置检查器](#检查-ledger)检查示例 Claim Ledger。

## 控制流程

`Product Reality → Evidence Gate → Break Scenarios → Exception Queue → Human Decision Record`

Public Lite Skill 可以帮助分析人员：

- 区分客户产品事实与协议／底层工具事实；
- 把有支持的 Claim 绑定到具体证据；
- 将缺失或范围错误的事实明确保留为 unknown；
- 拦截夸大陈述，同时保留原始 proposed claim；以及
- 将严重性、风险偏好、法律判断和最终批准保留给可问责的人类。

## RiskFirewall AI 项目家族

RiskFirewall AI 是共享同一治理方法的作品集项目家族，不是一个共享运行
引擎：

`声明边界 → 受约束或确定性执行 → 失败即关闭的证据闸门 → 可追溯审查包 → 可问责人工决策`

它只管理证据是否可以进入可问责的人工审查；它不批准、拒绝、执行、
部署或认证底层产品、模型、交易或控制。

| 项目 | 控制对象 | 角色 |
| --- | --- | --- |
| **[Product Risk Review](https://github.com/QiSun2026/product-risk-review-skill)** | 复杂投资产品及其 Claims | 二线证据审查 |
| **[Model Risk Review](https://github.com/QiSun2026/riskfirewall-model-risk-review)** | 模型与 AI 决策系统 | 开发者构建的二线式审查 |
| **[Risk Control Assurance](https://github.com/QiSun2026/crypto-audit-analytics-monitor-demo)** | 交易、流程与 AI Actions | 三线 Assurance 原型 |

三个仓库共享这套方法与人工责任边界，但不声称共享同一引擎、数据模型或
生产部署。

`RiskFirewall AI` 是组合展示名，不代表每个案例都使用 live model，
也不代表产品已经获批或系统已经成为生产环境的阻断控制。

## 作品集证据

完整的 Private workbench 已在两个刻意不同的证据环境中运行：

| 案例 | 证据环境 | 已记录路由 | 边界 |
| --- | --- | --- | --- |
| Bybit RWA Earn / PDO | 公开资料外部视角审查；`llm_used: false` | 3 支持、6 拦截、2 未知、1 人工 | 公开资料不能证明 Bybit 内部控制、法律签署、风险接受或产品批准。 |
| Pendle Earn / sUSDe | 使用保留的 operator-attested 模型输出进行受控模拟试验 | 8 暂定、1 等待证据而阻断、1 人工 | 模拟条款不是真实产品；不存在 provider-attested run、独立人工 gold 或合格模型表现结论。 |

选择 Bybit 案例，是因为公开资料足以支持尽调，但不足以确定内部条款和
控制；本练习检验公开证据边界，并非对 Bybit 产品或内部控制有效性的评价。

这些是作品集案例摘要，不能从本 Lite 仓库独立重跑。完整证据包、案例
注册表、原始模型输出、Reviewer 记录和审计链继续保存在 Private。
本公开 Skill 只包含通用的 declared-claim ledger 与结构检查器。

设计、已验证控制与限制详见
[PORTFOLIO_CASE_STUDY.zh-CN.md](PORTFOLIO_CASE_STUDY.zh-CN.md)。

## 安装

安装 Skill 目录：

```text
skills/product-risk-review-lite
```

调用方式：

```text
使用 $product-risk-review-lite 审查这些产品 Claims，生成包含明确证据
缺口的 claim ledger。
```

## 检查 Ledger

检查器只依赖 Python 标准库：

```text
python skills/product-risk-review-lite/scripts/validate_claim_ledger.py examples/claim-ledger.valid.json
```

它会拒绝重复 JSON key、未注册 Source ID、证据范围错配、未知字段和
自动决策字段。通过只表示声明的证据元数据在结构上保持一致。

## 验证全新克隆

公开验收套件与 Skill 调用分开，只依赖 `pytest`。在一个新的 clone 中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest-tmp
```

该套件验证公开的检查器和发布包完整性；不会访问 Private workbench、原始案例
材料或本地缓存。仓库内的临时目录已被 Git 忽略，避免复用全局 pytest 工作目录。

## Assurance boundary

检查器是 declaration-consistency guardrail，不是语义事实检查器。
它不能证明：

- 来源真实、最新、完整或具有法律控制力；
- 声明的证据范围分类真实；
- 自然语言不存在隐蔽的夸大；
- Reviewer 身份、结论质量或投资适当性；或
- 产品批准、上线就绪或生产控制有效性。

`declared_content_sha256` 是声明元数据，不是经认证的完整性证明。
正则检查可以拦截常见危险表述，但不是语义安全边界。所有重大产品
结论仍必须由可问责的人类审核。

自动决策始终为：

```text
automated_launch_decision: none
```

## 公开／私有版本映射

- 公开展示名：**RiskFirewall AI — Product Risk Review**
- Descriptor：**Complex Instruments · Second Line**
- 公开技术 Skill：`$product-risk-review-lite`
- Private 实施兼容名称：`Product Risk Review Copilot`

两个版本保持独立；Public 不导入或访问 Private workbench。

## 贡献边界

- **Owner：**确定目标、风险边界、产品定位和公开决策，并修正重大 Claim
  语义。
- **Agent 执行：**Managing Director / Codex 负责规划、实施、测试、文档和
  项目交付。
- **Agent 复核：**Claude Strategic Reviewer 与独立红队 Agent 仅进行只读
  质询和复核，不实施或修改文件。

完整的角色贡献说明见[项目案例](PORTFOLIO_CASE_STUDY.zh-CN.md)。

## 状态

`v0.1.2` 是当前双语作品集与品牌版本，只改变展示和公开文档，不改变
claim-ledger schema 或 validator 逻辑。当前 `main` 文档也完成了
RiskFirewall AI 项目家族合同对齐；不可变的 `v0.1.2` 发布产物没有改变。

本项目不构成投资建议、证据认证、产品批准或自动上线决定。

## 许可证

Copyright 2026 QiSun2026。使用
[Apache License, Version 2.0](LICENSE)，并参见 [NOTICE](NOTICE)。
