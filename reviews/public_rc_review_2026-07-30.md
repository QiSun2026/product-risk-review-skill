# Product Risk Review Lite RC review

Date: 2026-07-30

Scope: standalone public Skill release candidate. This record is internal
engineering evidence, not external Product Risk validation.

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
