# Release hashes

## Current main documentation snapshot — not a tagged release

- Artifact: local deterministic rebuild only; no GitHub Release asset.
- Bytes: `92023`
- SHA-256: `5eb3288b21f606e9101b72fda4e49a86d1f1d9ab621cfab4aa90f28efcf5f24f`
- Scope: post-`v0.1.2` public-surface wording, contribution disclosure and
  RiskFirewall AI family-contract alignment.
- Status: untagged documentation snapshot. It does not move or replace the
  immutable `v0.1.2` tag or Release asset recorded below.

## v0.1.2 candidate record — published release

- Artifact: `product-risk-review-lite-v0.1.2.zip`
- Bytes: `86657`
- SHA-256: `99d9e2331d7064b8f1788c7add26190585c4bbd1861d9c868ca0a6fbce135bc0`
- Format: stored ZIP entries, explicit Unix creator metadata, normalized LF
  line endings, fixed timestamps, fixed permissions, and a sorted allowlist.
- Status: published release. The annotated `v0.1.2` tag targets the release
  commit; final GitHub Actions evidence is recorded in the private Project
  Ledger.

## v0.1.1 candidate record — published release

- Artifact: `product-risk-review-lite-v0.1.1.zip`
- Bytes: `69241`
- SHA-256: `a61f7762439d050a5708cb7cc29c78d1ad7109ff747d2267f3f1e380dd920f4d`
- Format: stored ZIP entries, explicit Unix creator metadata, normalized LF
  line endings, fixed timestamps, fixed permissions, and a sorted allowlist.
- Status: published release. Final GitHub Actions run `30537639099` reproduced
  the recorded bytes and SHA-256 on both `ubuntu-latest` and
  `windows-latest`. Annotated tag `v0.1.1` targets commit
  `81f5eb2d86ed73d428db7df97832f029f216d120`.

The expected digest is checked by the test suite on both Linux and Windows CI.
This digest attests only to byte-for-byte package identity.

## v0.1.0 superseded record

`v0.1.0` did not set ZIP creator-platform metadata. Identical source content
therefore produced different central-directory bytes:

- Windows SHA-256:
  `e489597a7a0ad69ee498d3b7685de9c634b85a6c1c90156bf9f2547234b5c72c`
- Linux SHA-256:
  `b6c240297cee7d2450d71af87a3c9131b3e9940559294c4425ab1d91f6550ff8`

Neither digest is claimed as a portable `v0.1.0` release identity.
