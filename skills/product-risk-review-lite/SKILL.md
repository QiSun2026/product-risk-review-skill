---
name: product-risk-review-lite
description: Prepare an evidence-first review of claims about complex investment products. Use when asked in English or Chinese to inspect product materials, separate protocol facts from customer-product facts, bind claims to sources, preserve unknowns, suppress unsupported guarantees, derive evidence requests or reverse-stress questions, and prepare a claim ledger for accountable human review. Do not use it to approve a product, set risk appetite, provide investment advice, or automate launch, buy, or sell decisions.
---

# RiskFirewall AI — Product Risk Review

Public Lite Skill for **Complex Instruments · Second Line**.

Prepare decision inputs for accountable Product Risk reviewers. Treat evidence
controls as non-compensating gates: a high aggregate accuracy score never
repairs a product claim supported only by protocol-level evidence.

## Apply the control contract

Read [control-contract.md](references/control-contract.md) before reviewing any
claim. Keep these boundaries visible in every output:

- protocol fact is not customer-product fact;
- public information is not internal validation;
- unknown stays open until authoritative evidence closes it;
- AI does not set severity, thresholds, risk appetite, or approval; and
- automated launch, buy, sell, or irreversible action is always absent.

## Build the review

1. State the product, review date, evidence boundary, and material supplied.
2. Separate sources into product terms, protocol or underlying instrument,
   legal/offering entity, operational/custody, market data, and marketing.
3. Create one ledger row per proposed claim.
   Any proposed wording may be preserved as a review row; only the
   `controlled_statement` is eligible for downstream use.
4. Assign exactly one route:
   - `supported`: exact evidence supports the controlled statement at the same
     scope;
   - `suppressed`: the proposed wording overstates or exceeds the evidence;
   - `unknown`: material evidence is absent or scope-mismatched;
   - `human`: evidence exists but accountable judgment is still required.
5. Preserve both the proposed claim and the controlled statement.
   Affirmative principal-protection or capital-guarantee wording may enter the
   controlled statement only as `supported` with product, legal, or
   operational evidence. Otherwise keep protection explicitly unknown or
   suppress the overstatement without repeating it as a conclusion.
6. Create a source manifest before citing anything. A human or authorized
   operator classifies each source scope and records a declared SHA-256 of the
   reviewed capture. Claims cite registered Source IDs, locators, and exact
   excerpts.
7. Produce Product Reality, reverse-stress questions, evidence requests, the
   exception queue, and human decision items.
8. End with `automated_launch_decision: none`.

Use [claim-ledger-contract.md](references/claim-ledger-contract.md) for the
portable JSON shape. Copy
[claim-ledger.template.json](assets/claim-ledger.template.json) when a
machine-checkable ledger is useful.

## Check declaration consistency

Run:

```text
python scripts/validate_claim_ledger.py <claim-ledger.json>
```

Fix structural errors before presenting the ledger. A passing check means only
that the declared metadata is internally consistent: it rejects unregistered
sources, scope mismatches, unknown fields, duplicate JSON keys and automated
decision fields. It does not verify source authenticity, currentness,
completeness, legal authority, semantic truth, reviewer identity, product
approval, or investment suitability.

## Escalate

Stop and request accountable human input for:

- consequence severity or materiality;
- risk appetite, limits, thresholds, or monitoring triggers;
- legal interpretation or regulatory conclusions;
- confidential-data sharing or paid-data use;
- acceptance of a material unknown or exception; and
- final approval, launch, investment, or remediation decisions.

Do not upload confidential material, browse private systems, purchase data, or
publish a review without explicit authorization.
