# RiskFirewall AI — Product Risk Review

**Complex Instruments · Second Line**

[中文说明](README.zh-CN.md) ·
[Portfolio case study](PORTFOLIO_CASE_STUDY.md) ·
[Release hashes](https://github.com/QiSun2026/product-risk-review-skill/blob/main/RELEASE_HASHES.md)

This project checks whether claims about a complex investment product have
enough evidence, from the right scope, to enter accountable human review. When
support is missing or comes from the wrong layer, the ledger keeps the gap
visible instead of treating the claim as accepted.

The public repository packages this control as the installable **Public Lite
Skill**. Its technical invocation remains `$product-risk-review-lite` for
compatibility; the private implementation and historical project name remain
`Product Risk Review Copilot`.

**Start here:** read the [portfolio case study](PORTFOLIO_CASE_STUDY.md), or
[run the bundled validator](#check-a-ledger) against the example claim ledger.

## The control flow

`Product Reality → Evidence Gate → Break Scenarios → Exception Queue → Human Decision Record`

The Skill helps an analyst:

- separate customer-product facts from protocol or underlying-instrument
  facts;
- bind supported claims to exact evidence;
- preserve unsupported or wrong-scope facts as explicit unknowns;
- suppress overstatement without deleting the proposed claim; and
- reserve severity, risk appetite, legal interpretation and approval for
  accountable humans.

## RiskFirewall AI family

RiskFirewall AI is a portfolio family built around one governance method, not
one shared runtime:

`Declared boundary → constrained or deterministic execution → fail-closed evidence gate → traceable review package → accountable human decision`

It governs whether evidence may advance to accountable human review. It does
not approve, reject, execute, deploy or certify the underlying product, model,
transaction or control.

| Project | Control object | Role |
| --- | --- | --- |
| **[Product Risk Review](https://github.com/QiSun2026/product-risk-review-skill)** | Complex investment products and their claims | Second-line evidence review |
| **[Model Risk Review](https://github.com/QiSun2026/riskfirewall-model-risk-review)** | Models and AI decision systems | Developer-built, second-line-style review |
| **[Risk Control Assurance](https://github.com/QiSun2026/crypto-audit-analytics-monitor-demo)** | Transactions, processes and AI actions | Third-line assurance prototype |

The repositories share this method and human-authority boundary. They do not
claim a common engine, common data model or production deployment.

`RiskFirewall AI` is a portfolio display name. It does not imply that every
case uses a live model, that a product has been approved, or that the project
operates a production blocking control.

## Portfolio evidence

The complete private workbench has been exercised against two deliberately
different evidence contexts:

| Case | Evidence context | Recorded routing | Boundary |
| --- | --- | --- | --- |
| Bybit RWA Earn / PDO | Public-information outside-in review; `llm_used: false` | 3 supported, 6 suppressed, 2 unknown, 1 human | Public evidence does not establish Bybit internal controls, legal sign-off, risk acceptance or product approval. |
| Pendle Earn / sUSDe | Controlled synthetic trial with a preserved operator-attested model output | 8 provisional, 1 blocked pending evidence, 1 human | Synthetic terms are not a live offering; no provider-attested run, independent human gold or eligible model-performance claim exists. |

The Bybit case was selected because public materials are rich enough for
diligence but insufficient to establish internal terms and controls; the
exercise tests public-evidence boundaries and is not an evaluation of Bybit's
product or internal control effectiveness.

These are portfolio case summaries, not independently reproducible executions
from this Lite repository. The full evidence packages, case registries, raw
model output, reviewer records and audit chain remain private. The public Skill
contains a generic declared-claim ledger and checker only.

See [PORTFOLIO_CASE_STUDY.md](PORTFOLIO_CASE_STUDY.md) for the design,
demonstrated controls and limitations.

## Install

Install the Skill directory:

```text
skills/product-risk-review-lite
```

Then invoke it with:

```text
Use $product-risk-review-lite to review these product claims and produce a
claim ledger with explicit evidence gaps.
```

## Check a ledger

The bundled validator uses only the Python standard library:

```text
python skills/product-risk-review-lite/scripts/validate_claim_ledger.py examples/claim-ledger.valid.json
```

The checker rejects duplicate JSON keys, unregistered Source IDs, scope
mismatches, unknown properties and automated-decision fields. A valid result
means only that the declared evidence metadata is internally consistent.

## Verify a fresh clone

The public acceptance suite is separate from the Skill invocation and uses
only `pytest`. From a new clone, create an isolated environment and run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest-tmp
```

The suite exercises the public validator and release-package integrity checks;
it does not access the private workbench, raw case materials or local caches.
The repository-local temporary directory is ignored by Git and avoids reusing a
global pytest workspace.

## Assurance boundary

The checker is a declaration-consistency guardrail, not a semantic fact
checker. It cannot prove:

- source authenticity, currentness, completeness or legal authority;
- that a declared source scope is honest;
- that natural-language wording contains no subtle overstatement;
- reviewer identity, conclusion quality or investment suitability; or
- product approval, launch readiness or production control effectiveness.

`declared_content_sha256` is metadata, not authenticated integrity evidence.
Regex checks catch common unsafe wording but are not a semantic security
boundary. An accountable human must classify source scope and review every
material product conclusion.

The automated decision is always:

```text
automated_launch_decision: none
```

## Public/private split

- Public display name: **RiskFirewall AI — Product Risk Review**
- Descriptor: **Complex Instruments · Second Line**
- Public technical Skill: `$product-risk-review-lite`
- Private implementation compatibility name: `Product Risk Review Copilot`

The two distributions are intentionally separate. Public does not import or
access the private workbench.

## Contribution boundary

- **Owner:** set the objective, risk boundary, product positioning and
  publication decisions, and corrected material Claim semantics.
- **Agent execution:** Managing Director / Codex planned, implemented, tested,
  documented and delivered the project.
- **Agent review:** Claude Strategic Reviewer and independent red-team agents
  challenged the work read-only; they did not implement or modify files.

See the [portfolio case study](PORTFOLIO_CASE_STUDY.md) for the complete
role-based contribution statement.

## Status

`v0.1.2` is the current bilingual portfolio-and-brand release. It changes
presentation and public documentation, not the claim-ledger schema or
validator logic. The current `main` documentation also aligns this repository
with the RiskFirewall AI family contract; the immutable `v0.1.2` release
artifact is unchanged.

This project is not investment advice, evidence authentication, product
approval or an automated launch decision.

## License

Copyright 2026 QiSun2026. Licensed under the
[Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE).
