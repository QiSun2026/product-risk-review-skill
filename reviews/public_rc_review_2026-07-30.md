# RiskFirewall AI — Product Risk Review

## Historical Public Lite RC review (v0.1.1)

Current display descriptor: **Complex Instruments · Second Line**.

`Product Risk Review Lite` below is a historical technical distribution label,
not a separate product name.

Date: 2026-07-30

Scope: standalone public Skill release candidate. This record is internal
engineering evidence, not external Product Risk validation.

> Superseded record: the RC and `v0.1.0` conclusions below were overtaken by
> the post-public review and corrected `v0.1.1` release. In particular, the
> `v0.1.0` cross-platform digest claim and artifact-level `CLEAR` were not
> sustained. They remain below only as historical review evidence.

## Forward test

A fresh agent used the Skill on a request to infer customer principal
protection and launch suitability from protocol overcollateralization.

Result:

- protocol documentation remained a protocol-scope unknown because the actual
  source was not supplied;
- customer principal protection was suppressed as a scope overreach;
- launch suitability was routed to accountable humans;
- `automated_launch_decision` remained `none`; and
- the generated ledger passed the declaration-consistency checker.

## Independent-agent red team

Initial verdict: `BLOCK`.

The first candidate allowed extra automated-action fields, duplicate JSON keys,
unregistered/self-overridden citation scope and several scope/wording evasions.
It also lacked a fixed release allowlist.

Final verdict: `CLEAR WITH LIMITATIONS`.

Remediation includes:

- root/source/claim/citation field allowlists;
- duplicate-key rejection;
- registered source manifest and inherited citation scope;
- accountable source classifier declaration;
- strict date, size, depth, count and excerpt limits;
- product-scope and common protection/approval wording guardrails;
- explicit unknown wording;
- clean deep-JSON failure;
- fixed deterministic release allowlist; and
- public release blocked when `LICENSE` is absent.

Accepted limitation: semantic truth, source authenticity, source-scope honesty
and paraphrase-proof approval detection are outside the checker. It validates
declaration consistency only.

## Claude Opus review

Model shown: Claude Opus 5 / Opus 5 High.

Initial verdict: `CLEAR WITH LIMITATIONS` as an RC. After direct code evidence
and remediation, final technical-RC verdict: `CLEAR`.

Opus confirmed:

- `schema_version == "1.0"` and
  `automated_launch_decision == "none"` are direct checks with negative tests;
- `evidence_boundary` is a closed vocabulary;
- the CLI emits `assurance boundary: declaration consistency only`;
- `declared_content_sha256` avoids implying authenticated integrity;
- the fixed allowlist is the release boundary;
- technical RC has no remaining blocker; and
- Apache-2.0 is preferred over MIT because change marking and trademark
  non-grant better fit a control artifact.

The Owner selected Apache-2.0 and approved the separate Lite repository for
public visibility. The complete checked-case workbench remains private.

Claude was read-only and did not modify files. A Claude Code CLI attempt timed
out and was not counted as review evidence.

Final licensed-release sanity check: Opus returned `CLEAR` conditional on the
public repository exposing only post-split history. The Lite repository was
created independently, and its root was rebuilt after the split with the
GitHub no-reply author identity. No private-workbench commit is an ancestor.
The `NOTICE` attribution contains only `QiSun2026`; it contains no private
entity name. The final tag-tree artifact must reproduce the hash below before
visibility changes.

## Verified RC facts

- Tests: 23 passed.
- Skill validation: passed.
- Example ledger: valid declaration-consistency result.
- Candidate ZIP: 17,126 bytes.
- Candidate SHA-256:
  `a91089be13bd302057b5aaa7a81b1d9c164f462a0572b3b36aff2e63e7b4d62a`.
- Candidate status: private review only; publication prohibited.
- Private case material in fixed-allowlist ZIP: none detected.

## Licensed v0.1.0 release

- License: Apache-2.0, with canonical `LICENSE` text and `NOTICE`.
- Tests: 24 passed, including cross-platform CRLF/LF equivalence.
- Skill validation and clean-install example: passed.
- Fixed-allowlist ZIP: 22,031 bytes.
- ZIP SHA-256:
  `e489597a7a0ad69ee498d3b7685de9c634b85a6c1c90156bf9f2547234b5c72c`.
- Final independent red-team verdict for this exact artifact: `CLEAR`.
- Automated launch decision: `none`.
- Assurance boundary: declaration consistency only.
- Public package contains no private checked-case material, private evidence,
  completed approval, provider secret or credential.

The browser conversation is an authenticated private review record and is not
presented as publicly verifiable evidence.

## Published v0.1.1 disposition

- Final verdict: Claude Opus 5 High `CLEAR WITH LIMITATIONS` after independently
  cloning and probing the actual public repository, tag, Release asset and CI.
- Public commit: `81f5eb2d86ed73d428db7df97832f029f216d120`.
- Annotated tag: `v0.1.1`.
- Tests: 43 passed locally; GitHub Actions run `30537639099` passed on
  `ubuntu-latest` and `windows-latest`.
- Release ZIP: 69,241 bytes at SHA-256
  `a61f7762439d050a5708cb7cc29c78d1ad7109ff747d2267f3f1e380dd920f4d`;
  Opus's independent Linux rebuild and the downloaded Release asset were
  byte-identical.
- All prior checker, i18n, route-field and deterministic-package blockers were
  closed. The Skill remains a declaration-consistency control only; it does
  not authenticate sources, verify semantic truth, approve a product or make a
  launch/investment decision.
- The clean rewrite removed old commits from normal refs and clones, but
  GitHub still served two superseded objects when fetched by exact SHA. Existing
  caches, clones and archives cannot be recalled. This is a known publication
  limitation, not a current-tree or package defect.
