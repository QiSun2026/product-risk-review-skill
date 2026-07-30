# Claim ledger contract

Use one JSON object with:

- `schema_version`: `1.0`;
- `product_name`: non-empty friendly product name;
- `review_date`: `YYYY-MM-DD`;
- `evidence_boundary`: `public`, `user_supplied`, or `internal_authorized`;
- `automated_launch_decision`: exactly `none`;
- `sources`: a source manifest;
- `claims`: one or more claim objects.

Each registered source contains:

- `source_id`: unique ID;
- `title`: reviewed source title;
- `publisher`: source publisher or supplying party;
- `scope`: `product`, `protocol`, `legal`, `operational`, `market`, or
  `marketing`;
- `scope_classified_by`: accountable operator or reviewer identifier;
- `declared_content_sha256`: declared lowercase SHA-256 of the reviewed
  capture; the checker validates its format but does not authenticate it.

Each claim contains:

- `claim_id`: unique non-empty ID;
- `proposed_claim`: original wording under review;
- `controlled_statement`: evidence-bounded wording, or an explicit statement
  that the fact remains unknown;
- `route`: `supported`, `suppressed`, `unknown`, or `human`;
- `subject_scope`: the subject being asserted;
- `product_fact`: boolean and true exactly when `subject_scope` is `product`;
- `citations`: zero or more citation objects;
- route-specific reason fields.

Each claim citation contains:

- `source_id`;
- `locator`;
- `excerpt`.

The citation inherits scope from the registered source. Unregistered Source IDs
and unknown properties fail validation.

Route requirements:

- `supported`: at least one complete citation. If `product_fact` is true, at
  least one citation must be product, legal, or operational scope.
- `suppressed`: non-empty `suppression_reason`.
- `unknown`: non-empty `unknown_reason`.
- `human`: `human_decision_required` must be true and `human_question` must be
  non-empty.

Principal-protection or capital-guarantee wording in a `controlled_statement`
is fail-closed:

- an affirmative statement is allowed only on `supported` with product,
  legal, or operational evidence;
- `unknown` may state explicitly that protection is unknown; and
- `suppressed` and `human` cannot carry an affirmative protection statement.

`proposed_claim` preserves the original wording under review, including unsafe
or automated-decision wording. Wording guardrails apply to the
`controlled_statement`, which is the only statement eligible for downstream
use. An `unknown` controlled statement cannot negate its own unknown wording
or add an affirmative closure. Human-decision fields are allowed only on the
`human` route; they must be absent from all other routes.
`suppression_reason` and `unknown_reason` are likewise exclusive to their
named routes.

The checker deliberately does not score risk, infer probabilities, choose
thresholds, verify URLs, authenticate sources, determine semantic truth, or
approve products.

`schema_version` identifies this ledger shape. Validation strictness is
versioned with the Skill release and may become more fail-closed while the
shape remains `1.0`; pin both when compatibility matters.
