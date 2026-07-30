# Product Risk Review Lite

`product-risk-review-lite` is a public, evidence-first Codex Skill for
reviewing claims about complex investment products.

It helps an analyst:

- separate customer-product facts from protocol or underlying-instrument facts;
- bind supported claims to exact evidence;
- keep unsupported facts explicitly unknown;
- suppress overstatement without deleting the original proposed claim; and
- reserve severity, risk appetite, legal interpretation and approval for
  accountable humans.

The public package is intentionally smaller than the private Product Risk
Review Copilot. It does not contain private checked-case material, case
registries, model outputs, reviewer records, live data integrations or launch
logic.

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

The bundled validator uses only the Python standard library. Run the same
one-line command in PowerShell, Command Prompt, bash, or zsh:

```text
python skills/product-risk-review-lite/scripts/validate_claim_ledger.py examples/claim-ledger.valid.json
```

The checker rejects duplicate JSON keys, unregistered Source IDs, scope
mismatches, unknown properties and automated-decision fields. It checks the
consistency of declared evidence metadata; it does not establish that a source
is authentic, current, complete or legally controlling.

The public and private Skills can coexist:

- public: `$product-risk-review-lite`;
- private full workbench: `$product-risk-review`.

The Lite package does not reproduce or access the private workbench.

## Assurance boundary

The checker is a declaration-consistency guardrail, not a semantic fact checker.
It cannot prove that:

- a source capture is authentic or that its declared SHA-256 was recorded
  honestly;
- a declared source scope matches its real legal or product authority;
- natural-language wording contains no cleverly paraphrased approval,
  protection or action claim; or
- an analyst's conclusion is correct, complete or suitable for investment.

An accountable operator must classify source scope and review every material
product conclusion. `declared_content_sha256` is metadata, not an authenticated
integrity result. Regex checks catch common unsafe wording but are not a
semantic security boundary. Chinese customer/user terms are classified
conservatively and may over-block a protocol-participant statement; resolve
that case through accountable scope review, not by treating the validator as
semantic truth.

`schema_version: 1.0` identifies the ledger shape. Validator strictness follows
the tagged Skill release and may become more fail-closed without changing that
shape, so automated users should pin the release tag as well as the schema.

## Status

`v0.1.0` is retained as a superseded release record after post-public review
found that its ZIP digest was host-platform dependent. `v0.1.1` is the
cross-platform deterministic successor candidate. See
[RELEASE_HASHES.md](https://github.com/QiSun2026/product-risk-review-skill/blob/main/RELEASE_HASHES.md)
for the authoritative artifact record.

This package is a declaration-consistency control, not evidence
authentication, investment advice, product approval or a launch decision.

## License

Copyright 2026 QiSun2026. Licensed under the
[Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE).
