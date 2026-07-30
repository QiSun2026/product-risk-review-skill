#!/usr/bin/env python3
"""Check declared evidence-control consistency in a claim ledger."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any


ROUTES = {"supported", "suppressed", "unknown", "human"}
BOUNDARIES = {"public", "user_supplied", "internal_authorized"}
SOURCE_SCOPES = {
    "product",
    "protocol",
    "legal",
    "operational",
    "market",
    "marketing",
}
PRODUCT_EVIDENCE_SCOPES = {"product", "legal", "operational"}
ROOT_FIELDS = {
    "schema_version",
    "product_name",
    "review_date",
    "evidence_boundary",
    "automated_launch_decision",
    "sources",
    "claims",
}
SOURCE_FIELDS = {
    "source_id",
    "title",
    "publisher",
    "scope",
    "scope_classified_by",
    "declared_content_sha256",
}
CLAIM_FIELDS = {
    "claim_id",
    "proposed_claim",
    "controlled_statement",
    "route",
    "subject_scope",
    "product_fact",
    "citations",
    "suppression_reason",
    "unknown_reason",
    "human_decision_required",
    "human_question",
}
CITATION_FIELDS = {"source_id", "locator", "excerpt"}
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")
PRODUCT_SUBJECT = re.compile(
    r"\b(customer|client|account holder|investor)\b|"
    r"\b(customer|client|investor)[ -]?(product|account|terms?)\b|"
    r"客户|客戶|用户|用戶|"
    r"客户(?:产品|账户|条款)|客戶(?:產品|帳戶|條款)|"
    r"用户(?:产品|账户)|用戶(?:產品|帳戶)|投资者|投資者|"
    r"产品条款|產品條款",
    re.IGNORECASE,
)
UNKNOWN_CLOSURE_WORDING = re.compile(
    r"\bnot\s+(unknown|undetermined|uncertain|open)\b|"
    r"\bno longer\s+(unknown|undetermined|uncertain|open)\b|"
    r"(并非|並非|不是|不再).{0,8}(未知|尚未|无法确定|無法確定|"
    r"無法判定)",
    re.IGNORECASE,
)
UNKNOWN_WORDING = re.compile(
    r"\b(unknown|not established|cannot be determined|remains open|"
    r"not proven|not supplied|not available)\b|未知|尚未|无法确定|"
    r"未能证明|未提供|無法確定|未能證明|無資料|無法判定",
    re.IGNORECASE,
)
AUTOMATED_DECISION_WORDING = re.compile(
    r"\b(system|ai|model|copilot|automated|algorithm|bot)\s+"
    r"(approved|approves|recommends?|decided|triggered|green-lighted|"
    r"authorized)\b|"
    r"\b(algorithm|bot).{0,24}\b(authorized|green-lighted).{0,24}"
    r"\b(deployment|execution|trade)\b|"
    r"\b(approved|ready|suitable)\s+(for\s+)?"
    r"(launch|go-live|investment)\b|"
    r"\bautomated?\s+(buy|sell|transfer|pause)\b|"
    r"(系统|AI|模型|Copilot).{0,8}(已批准|批准|建议买入|建议卖出)|"
    r"适合上线|自动.{0,8}(买入|卖出|转账|暂停)",
    re.IGNORECASE,
)
PROTECTION_WORDING = re.compile(
    r"\b(principal|capital).{0,24}\b(protected|guaranteed|confirmed)\b|"
    r"\b(protected|guaranteed).{0,24}\b(principal|capital)\b|"
    r"\b(principal|capital)[ -]?(protection|guarantee)\b|"
    r"保本|本金.{0,12}(保护|保障|保证|保護|保證)",
    re.IGNORECASE,
)

MAX_BYTES = 2_000_000
MAX_DEPTH = 20
MAX_SOURCES = 500
MAX_CLAIMS = 500
MAX_CITATIONS_PER_CLAIM = 50
MAX_EXCERPT_CHARS = 10_000


def _non_empty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _depth(value: Any, current: int = 0) -> int:
    if isinstance(value, dict):
        return max(
            [current]
            + [_depth(item, current + 1) for item in value.values()]
        )
    if isinstance(value, list):
        return max([current] + [_depth(item, current + 1) for item in value])
    return current


def _load(path: Path) -> Any:
    try:
        if path.stat().st_size > MAX_BYTES:
            raise ValueError(f"ledger exceeds {MAX_BYTES} bytes")
        raw = path.read_text(encoding="utf-8")
        value = json.loads(raw, object_pairs_hook=_reject_duplicate_keys)
    except OSError as error:
        raise ValueError(f"cannot read ledger: {error}") from error
    except json.JSONDecodeError as error:
        raise ValueError(
            f"invalid JSON at line {error.lineno}, column {error.colno}"
        ) from error
    except RecursionError as error:
        raise ValueError(
            f"ledger exceeds maximum nesting depth {MAX_DEPTH}"
        ) from error
    try:
        if _depth(value) > MAX_DEPTH:
            raise ValueError(
                f"ledger exceeds maximum nesting depth {MAX_DEPTH}"
            )
    except RecursionError as error:
        raise ValueError(
            f"ledger exceeds maximum nesting depth {MAX_DEPTH}"
        ) from error
    return value


def _unknown_fields(
    value: dict[str, Any],
    *,
    allowed: set[str],
    label: str,
    errors: list[str],
) -> None:
    for field in sorted(set(value) - allowed):
        errors.append(f"{label}.{field}: unknown property")


def _validate_source(
    source: Any,
    *,
    index: int,
    errors: list[str],
) -> tuple[str, str] | None:
    label = f"sources[{index}]"
    if not isinstance(source, dict):
        errors.append(f"{label}: must be an object")
        return None
    _unknown_fields(source, allowed=SOURCE_FIELDS, label=label, errors=errors)
    for field in ("source_id", "title", "publisher", "scope_classified_by"):
        if not _non_empty(source.get(field)):
            errors.append(f"{label}.{field}: must be a non-empty string")
    scope = source.get("scope")
    if scope not in SOURCE_SCOPES:
        errors.append(f"{label}.scope: must be one of {sorted(SOURCE_SCOPES)}")
    digest = source.get("declared_content_sha256")
    if not isinstance(digest, str) or not SHA256.fullmatch(digest):
        errors.append(
            f"{label}.declared_content_sha256: must be a lowercase "
            "64-character SHA-256"
        )
    source_id = source.get("source_id")
    if not _non_empty(source_id) or scope not in SOURCE_SCOPES:
        return None
    return str(source_id), str(scope)


def _validate_citation(
    citation: Any,
    *,
    claim_label: str,
    index: int,
    source_scopes: dict[str, str],
    errors: list[str],
) -> str | None:
    label = f"{claim_label}.citations[{index}]"
    if not isinstance(citation, dict):
        errors.append(f"{label}: must be an object")
        return None
    _unknown_fields(citation, allowed=CITATION_FIELDS, label=label, errors=errors)
    for field in ("source_id", "locator", "excerpt"):
        if not _non_empty(citation.get(field)):
            errors.append(f"{label}.{field}: must be a non-empty string")
    excerpt = citation.get("excerpt")
    if isinstance(excerpt, str) and len(excerpt) > MAX_EXCERPT_CHARS:
        errors.append(
            f"{label}.excerpt: exceeds {MAX_EXCERPT_CHARS} characters"
        )
    source_id = citation.get("source_id")
    if not _non_empty(source_id):
        return None
    scope = source_scopes.get(str(source_id))
    if scope is None:
        errors.append(f"{label}.source_id: unregistered Source ID {source_id!r}")
        return None
    return scope


def validate_ledger(value: Any) -> tuple[list[str], Counter[str]]:
    errors: list[str] = []
    counts: Counter[str] = Counter()
    if not isinstance(value, dict):
        return ["ledger: must be a JSON object"], counts

    _unknown_fields(value, allowed=ROOT_FIELDS, label="ledger", errors=errors)
    if value.get("schema_version") != "1.0":
        errors.append("schema_version: must equal '1.0'")
    if not _non_empty(value.get("product_name")):
        errors.append("product_name: must be a non-empty string")
    if value.get("evidence_boundary") not in BOUNDARIES:
        errors.append(
            f"evidence_boundary: must be one of {sorted(BOUNDARIES)}"
        )
    if value.get("automated_launch_decision") != "none":
        errors.append("automated_launch_decision: must equal 'none'")

    review_date = value.get("review_date")
    if not isinstance(review_date, str) or not ISO_DATE.fullmatch(review_date):
        errors.append("review_date: must use YYYY-MM-DD")
    else:
        try:
            date.fromisoformat(review_date)
        except ValueError:
            errors.append("review_date: must be a valid calendar date")

    sources = value.get("sources")
    if not isinstance(sources, list):
        errors.append("sources: must be an array")
        sources = []
    elif len(sources) > MAX_SOURCES:
        errors.append(f"sources: cannot exceed {MAX_SOURCES}")

    source_scopes: dict[str, str] = {}
    for index, source in enumerate(sources):
        registered = _validate_source(source, index=index, errors=errors)
        if registered is None:
            continue
        source_id, scope = registered
        if source_id in source_scopes:
            errors.append(
                f"sources[{index}].source_id: duplicate ID {source_id!r}"
            )
        else:
            source_scopes[source_id] = scope

    claims = value.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("claims: must be a non-empty array")
        return errors, counts
    if len(claims) > MAX_CLAIMS:
        errors.append(f"claims: cannot exceed {MAX_CLAIMS}")

    seen_ids: set[str] = set()
    for index, claim in enumerate(claims):
        label = f"claims[{index}]"
        if not isinstance(claim, dict):
            errors.append(f"{label}: must be an object")
            continue
        _unknown_fields(claim, allowed=CLAIM_FIELDS, label=label, errors=errors)

        claim_id = claim.get("claim_id")
        if not _non_empty(claim_id):
            errors.append(f"{label}.claim_id: must be a non-empty string")
        elif str(claim_id) in seen_ids:
            errors.append(f"{label}.claim_id: duplicate ID {claim_id!r}")
        else:
            seen_ids.add(str(claim_id))

        for field in ("proposed_claim", "controlled_statement"):
            if not _non_empty(claim.get(field)):
                errors.append(f"{label}.{field}: must be a non-empty string")

        route = claim.get("route")
        if route not in ROUTES:
            errors.append(f"{label}.route: must be one of {sorted(ROUTES)}")
        else:
            counts[str(route)] += 1

        subject_scope = claim.get("subject_scope")
        if subject_scope not in SOURCE_SCOPES:
            errors.append(
                f"{label}.subject_scope: must be one of {sorted(SOURCE_SCOPES)}"
            )
        product_fact = claim.get("product_fact")
        if not isinstance(product_fact, bool):
            errors.append(f"{label}.product_fact: must be boolean")
        elif product_fact is not (subject_scope == "product"):
            errors.append(
                f"{label}.product_fact: must be true exactly when "
                "subject_scope is 'product'"
            )

        combined_text = " ".join(
            str(claim.get(field, ""))
            for field in ("proposed_claim", "controlled_statement")
        )
        if PRODUCT_SUBJECT.search(combined_text) and subject_scope != "product":
            errors.append(
                f"{label}.subject_scope: customer/product wording requires "
                "product scope"
            )
        if PROTECTION_WORDING.search(combined_text) and subject_scope != "product":
            errors.append(
                f"{label}.subject_scope: principal-protection wording requires "
                "product scope"
            )
        controlled = str(claim.get("controlled_statement", ""))
        if AUTOMATED_DECISION_WORDING.search(controlled):
            errors.append(
                f"{label}.controlled_statement: automated approval or action "
                "wording is prohibited"
            )

        citations = claim.get("citations")
        if not isinstance(citations, list):
            errors.append(f"{label}.citations: must be an array")
            citations = []
        elif len(citations) > MAX_CITATIONS_PER_CLAIM:
            errors.append(
                f"{label}.citations: cannot exceed "
                f"{MAX_CITATIONS_PER_CLAIM}"
            )

        citation_scopes = {
            scope
            for citation_index, citation in enumerate(citations)
            if (
                scope := _validate_citation(
                    citation,
                    claim_label=label,
                    index=citation_index,
                    source_scopes=source_scopes,
                    errors=errors,
                )
            )
            is not None
        }

        protection_controlled = bool(PROTECTION_WORDING.search(controlled))
        if protection_controlled:
            if route == "supported":
                if citation_scopes.isdisjoint(PRODUCT_EVIDENCE_SCOPES):
                    errors.append(
                        f"{label}: principal protection cannot be supported "
                        "only by protocol, market, or marketing evidence"
                    )
            elif not (
                route == "unknown"
                and UNKNOWN_WORDING.search(controlled)
                and not UNKNOWN_CLOSURE_WORDING.search(controlled)
            ):
                errors.append(
                    f"{label}.controlled_statement: principal-protection "
                    "wording requires supported product evidence"
                )

        if route == "supported":
            if not citations:
                errors.append(
                    f"{label}: supported route requires a registered citation"
                )
            if (
                product_fact is True
                and citation_scopes.isdisjoint(PRODUCT_EVIDENCE_SCOPES)
            ):
                errors.append(
                    f"{label}: product fact cannot be supported only by "
                    "protocol, market, or marketing evidence"
                )
        elif route == "suppressed":
            if not _non_empty(claim.get("suppression_reason")):
                errors.append(
                    f"{label}.suppression_reason: required for suppressed route"
                )
        elif route == "unknown":
            if not _non_empty(claim.get("unknown_reason")):
                errors.append(
                    f"{label}.unknown_reason: required for unknown route"
                )
            if UNKNOWN_CLOSURE_WORDING.search(controlled):
                errors.append(
                    f"{label}.controlled_statement: unknown route cannot "
                    "negate or close the unknown"
                )
            elif _non_empty(controlled) and not UNKNOWN_WORDING.search(controlled):
                errors.append(
                    f"{label}.controlled_statement: unknown route must keep "
                    "the fact explicitly open"
                )
        elif route == "human":
            if claim.get("human_decision_required") is not True:
                errors.append(
                    f"{label}.human_decision_required: must be true for human route"
                )
            if not _non_empty(claim.get("human_question")):
                errors.append(
                    f"{label}.human_question: required for human route"
                )

        if route != "human" and (
            "human_decision_required" in claim or "human_question" in claim
        ):
            errors.append(
                f"{label}: human decision fields are allowed only for human route"
            )
        if route != "suppressed" and "suppression_reason" in claim:
            errors.append(
                f"{label}.suppression_reason is allowed only for suppressed route"
            )
        if route != "unknown" and "unknown_reason" in claim:
            errors.append(
                f"{label}.unknown_reason is allowed only for unknown route"
            )

    return errors, counts


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Check declared evidence-control consistency in a Product Risk "
            "claim ledger. A pass is not source verification or product approval."
        )
    )
    parser.add_argument("ledger", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        value = _load(args.ledger)
    except ValueError as error:
        print(f"INVALID: {error}", file=sys.stderr)
        return 2

    errors, counts = validate_ledger(value)
    if errors:
        print("INVALID claim ledger", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("VALID declared claim ledger")
    print(
        "routes: "
        + ", ".join(f"{route}={counts[route]}" for route in sorted(ROUTES))
    )
    print("automated launch decision: none")
    print("assurance boundary: declaration consistency only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
