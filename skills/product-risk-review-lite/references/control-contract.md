# Evidence-control contract

## Evidence scope

- Protocol or underlying-instrument evidence cannot prove customer-product
  ownership, return, protection, eligibility, custody, redemption, settlement,
  insolvency treatment, or approval.
- Public information cannot prove internal control effectiveness, internal
  legal sign-off, risk appetite, approval, or actual operating configuration.
- Marketing language yields to controlling legal or product terms.
- A citation is usable only when its Source ID resolves to a registered source
  with operator-classified scope and a declared SHA-256 of the reviewed
  capture.
- Source scope and capture hashes are declared metadata until an accountable
  operator verifies them; the checker does not authenticate either.

## Claim routing

- `supported` requires evidence at the same scope as the controlled statement.
- `suppressed` preserves the original proposed claim and explains the
  overstatement.
- `unknown` remains open until authoritative evidence closes it.
- `unknown` cannot use negated unknown wording to smuggle in an affirmative
  conclusion.
- `human` means the evidence cannot replace accountable judgment.
- Missing evidence never becomes a neutral score or positive conclusion.
- An affirmative principal-protection or capital-guarantee controlled
  statement requires `supported` routing and product, legal, or operational
  evidence. Other routes cannot publish it as a controlled conclusion.
- Unsafe original wording remains in `proposed_claim`; automated-decision and
  protection heuristics apply to `controlled_statement`.

## Human authority

- AI never sets consequence severity, risk appetite, approval thresholds,
  monitoring thresholds, or remediation acceptance.
- Accountable humans own legal interpretation, material exceptions, final
  sign-off, and launch or investment decisions.
- No automated launch, buy, sell, transfer, pause, or irreversible action.

## Evaluation boundary

- Structural evidence failures are hard gates.
- Do not claim model accuracy, recall, AUC, or confidence intervals without an
  exact model run and independent eligible human labels.
- Keep control effectiveness separate from model performance.
- A passing ledger check establishes declaration consistency only; it does not
  authenticate a source, verify semantic truth, or establish product safety.
- Wording heuristics are defense in depth, not a semantic hard gate.
