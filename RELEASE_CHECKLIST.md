# Release checklist

- [x] Owner approved repository visibility and Apache-2.0 license.
- [x] Release is generated from the fixed allowlist; scans are defense in depth,
      not the release boundary.
- [x] The public portfolio narrative may name only the verified
      public-information Bybit case and controlled synthetic Pendle case. No
      private case package, internal path, credential, personal data,
      completed review or confidential source material appears within the
      allowlist.
- [x] `product-risk-review-lite` does not conflict with the private
      `product-risk-review` Skill.
- [x] Unit tests pass.
- [x] The valid example passes the bundled checker.
- [x] Duplicate-key, unregistered-source, protocol-to-product, unknown-closure
      and automated-decision attacks fail.
- [x] Skill validator passes.
- [x] The published `v0.1.1` independent red team, Claude Opus review,
      clean-install forward test and final ZIP digest remain recorded below.
- [x] The corresponding `v0.1.2` reviews, forward test and final digest are
      recorded in the version-scoped checklist below.

Publication does not establish product approval, source authenticity, model
performance or external Product Risk validation.

## v0.1.0 release record

- Status: superseded after post-public review; do not use its digest as a
  cross-platform reproducibility claim.
- License: Apache-2.0
- Tests: 24 passed
- Skill validation: passed
- Declared-ledger example: passed
- Automated launch decision: `none`
- Assurance boundary: declaration consistency only
- ZIP size and SHA-256: recorded outside the ZIP after the final deterministic
  build to avoid a self-referential manifest.
- Tag, remote commit and public visibility: verified as the post-build
  publication action and recorded in the private project ledger.

## v0.1.1 candidate

- [x] ZIP members use explicit Unix metadata and stored entries to avoid host
      OS and zlib-version digest drift.
- [x] Linux and Windows CI both build the release package.
- [x] Principal-protection wording fails closed across all routes.
- [x] Simplified and Traditional Chinese unknown wording is covered.
- [x] Bare Chinese customer/user wording cannot be relabeled as protocol scope.
- [x] Negated unknown wording cannot smuggle in an affirmative conclusion.
- [x] Human-decision fields cannot be carried by a non-human route.
- [x] Route-specific reason fields cannot be carried by another route.
- [x] The current default and versioned ZIPs both match the recorded candidate
      digest.
- Tests: 43 passed.
- [ ] Published SHA-256 matches `RELEASE_HASHES.md` on both CI platforms.
- [x] Exact-commit red team and Opus 5 High advisory re-review are `CLEAR WITH
      LIMITATIONS`; accepted limitations are documented.
- [x] Owner selected a clean-history replacement for `v0.1.1`; old public
      tags and reachable branch history must be removed during publication.

## v0.1.2 release

- [x] Human-visible branding is consistently
      `RiskFirewall AI — Product Risk Review`.
- [x] Descriptor is consistently `Complex Instruments · Second Line`.
- [x] `$product-risk-review-lite`, repository paths and archive paths remain
      technical compatibility identifiers rather than competing product names.
- [x] English and Chinese public narratives preserve the same evidence,
      human-decision and no-approval boundaries.
- [x] Named case summaries disclose that Bybit is public-information only and
      Pendle is controlled synthetic and not independently reproducible from
      this Lite repository.
- [x] No private evidence package, raw source capture, model output, reviewer
      record, audit database, authenticated review URL or internal ledger is
      included.
- [x] Claim-ledger schema and validator logic are unchanged.
- [x] Full public tests, Skill validation, clean-install forward test and
      independent red-team review pass.
- [x] Final ZIP digest is recorded and independently reproduced.
- [x] Claude Opus 5 High completes read-only review of public candidate
      `e706b1c` with verdict `CLEAR WITH LIMITATIONS` and no blocker.
- [x] Owner-authorized public commit, annotated `v0.1.2` tag and repository
      state are verified as publication actions and recorded in the private
      Project Ledger.
