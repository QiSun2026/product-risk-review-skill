# Release checklist

- [x] Owner approved repository visibility and Apache-2.0 license.
- [x] Release is generated from the fixed allowlist; scans are defense in depth,
      not the release boundary.
- [x] No private case name, internal path, credential, personal data, completed
      review or confidential source material appears within that allowlist.
- [x] `product-risk-review-lite` does not conflict with the private
      `product-risk-review` Skill.
- [x] Unit tests pass.
- [x] The valid example passes the bundled checker.
- [x] Duplicate-key, unregistered-source, protocol-to-product, unknown-closure
      and automated-decision attacks fail.
- [x] Skill validator passes.
- [x] Independent red team and Claude Opus review are recorded.
- [x] Clean-install forward test passes.
- [x] Release ZIP is generated from a fixed allowlist and its SHA-256 is
      recorded.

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
