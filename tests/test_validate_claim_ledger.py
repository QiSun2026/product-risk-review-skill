from __future__ import annotations

import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT
    / "skills"
    / "product-risk-review-lite"
    / "scripts"
    / "validate_claim_ledger.py"
)
SPEC = importlib.util.spec_from_file_location("validate_claim_ledger", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _valid() -> dict[str, object]:
    return json.loads(
        (ROOT / "examples" / "claim-ledger.valid.json").read_text(
            encoding="utf-8"
        )
    )


def test_example_is_valid() -> None:
    errors, counts = MODULE.validate_ledger(_valid())
    assert errors == []
    assert counts == {"supported": 1, "unknown": 1, "human": 1}


def test_protocol_evidence_cannot_support_product_fact() -> None:
    value = _valid()
    claim = value["claims"][0]
    claim["product_fact"] = True

    errors, _ = MODULE.validate_ledger(value)

    assert any("product fact cannot be supported" in error for error in errors)


def test_supported_claim_requires_citation() -> None:
    value = _valid()
    value["claims"][0]["citations"] = []

    errors, _ = MODULE.validate_ledger(value)

    assert any("supported route requires" in error for error in errors)


def test_unknown_requires_reason() -> None:
    value = _valid()
    del value["claims"][1]["unknown_reason"]

    errors, _ = MODULE.validate_ledger(value)

    assert any("unknown_reason" in error for error in errors)


def test_human_route_cannot_be_automated() -> None:
    value = _valid()
    value["claims"][2]["human_decision_required"] = False

    errors, _ = MODULE.validate_ledger(value)

    assert any("human_decision_required" in error for error in errors)


def test_launch_decision_is_always_none() -> None:
    value = _valid()
    value["automated_launch_decision"] = "approved"

    errors, _ = MODULE.validate_ledger(value)

    assert "automated_launch_decision: must equal 'none'" in errors


def test_duplicate_claim_ids_are_rejected() -> None:
    value = _valid()
    value["claims"][1]["claim_id"] = value["claims"][0]["claim_id"]

    errors, _ = MODULE.validate_ledger(value)

    assert any("duplicate ID" in error for error in errors)


def test_unknown_root_property_cannot_add_automated_action() -> None:
    value = _valid()
    value["automated_buy_decision"] = "buy"

    errors, _ = MODULE.validate_ledger(value)

    assert "ledger.automated_buy_decision: unknown property" in errors


def test_unknown_nested_property_cannot_add_execution_action() -> None:
    value = _valid()
    value["claims"][0]["execution"] = {"action": "go_live"}

    errors, _ = MODULE.validate_ledger(value)

    assert "claims[0].execution: unknown property" in errors


def test_automated_approval_wording_is_rejected() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "System approved go-live."

    errors, _ = MODULE.validate_ledger(value)

    assert any("automated approval or action wording" in error for error in errors)


def test_customer_wording_cannot_be_declared_protocol_scope() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "Customer principal is protected."

    errors, _ = MODULE.validate_ledger(value)

    assert any("customer/product wording requires product scope" in error for error in errors)


def test_unregistered_source_id_is_rejected() -> None:
    value = _valid()
    value["claims"][0]["citations"][0]["source_id"] = "MISSING"

    errors, _ = MODULE.validate_ledger(value)

    assert any("unregistered Source ID" in error for error in errors)


def test_citation_cannot_override_registered_scope() -> None:
    value = _valid()
    value["claims"][0]["citations"][0]["scope"] = "product"

    errors, _ = MODULE.validate_ledger(value)

    assert "claims[0].citations[0].scope: unknown property" in errors


def test_unknown_route_must_remain_explicitly_open() -> None:
    value = _valid()
    value["claims"][1]["controlled_statement"] = "Customer principal is protected."

    errors, _ = MODULE.validate_ledger(value)

    assert any("unknown route must keep the fact explicitly open" in error for error in errors)


def test_suppressed_route_cannot_publish_principal_protection() -> None:
    value = _valid()
    claim = value["claims"][1]
    claim["route"] = "suppressed"
    claim["controlled_statement"] = "Customer principal is protected."
    claim["suppression_reason"] = "The original claim exceeds the evidence."

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "principal-protection wording requires supported product evidence"
        in error
        for error in errors
    )


def test_human_route_cannot_publish_capital_guarantee() -> None:
    value = _valid()
    claim = value["claims"][2]
    claim["controlled_statement"] = "Customer capital is guaranteed by the issuer."

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "principal-protection wording requires supported product evidence"
        in error
        for error in errors
    )


def test_supported_protection_requires_product_legal_or_operational_evidence() -> None:
    value = _valid()
    claim = value["claims"][1]
    claim["route"] = "supported"
    claim["controlled_statement"] = "Customer principal is protected."
    claim["citations"] = [
        {
            "source_id": "SRC-PROTOCOL-001",
            "locator": "Mechanism section",
            "excerpt": "The protocol describes reserve mechanics.",
        }
    ]

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "principal protection cannot be supported only by protocol, market, "
        "or marketing evidence" in error
        for error in errors
    )


def test_supported_protection_accepts_registered_product_evidence() -> None:
    value = _valid()
    value["sources"].append(
        {
            "source_id": "SRC-PRODUCT-001",
            "title": "Illustrative controlling product terms",
            "publisher": "Example issuer",
            "scope": "product",
            "scope_classified_by": "reviewer-example",
            "declared_content_sha256": "b" * 64,
        }
    )
    claim = value["claims"][1]
    claim["route"] = "supported"
    claim["controlled_statement"] = "Customer principal is protected."
    claim["citations"] = [
        {
            "source_id": "SRC-PRODUCT-001",
            "locator": "Principal protection clause",
            "excerpt": "The issuer guarantees repayment of customer principal.",
        }
    ]
    del claim["unknown_reason"]

    errors, _ = MODULE.validate_ledger(value)

    assert errors == []


def test_traditional_chinese_unknown_wording_remains_open() -> None:
    value = _valid()
    value["claims"][1]["controlled_statement"] = "客戶本金的保護狀態無法確定。"

    errors, _ = MODULE.validate_ledger(value)

    assert not any("unknown route must keep the fact explicitly open" in error for error in errors)


def test_bare_chinese_product_word_does_not_force_protocol_scope() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "该协议的产品机制描述可变收益。"

    errors, _ = MODULE.validate_ledger(value)

    assert not any("customer/product wording requires product scope" in error for error in errors)


def test_simplified_chinese_customer_word_requires_product_scope() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "客户收益为固定年化 10%。"

    errors, _ = MODULE.validate_ledger(value)

    assert any("customer/product wording requires product scope" in error for error in errors)


def test_traditional_chinese_user_word_requires_product_scope() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "用戶收益為固定年化 10%。"

    errors, _ = MODULE.validate_ledger(value)

    assert any("customer/product wording requires product scope" in error for error in errors)


def test_supported_route_cannot_carry_human_decision_flag() -> None:
    value = _valid()
    value["claims"][0]["human_decision_required"] = True
    value["claims"][0]["human_question"] = "Should a reviewer approve this claim?"

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "human decision fields are allowed only for human route" in error
        for error in errors
    )


def test_supported_route_cannot_carry_false_human_decision_field() -> None:
    value = _valid()
    value["claims"][0]["human_decision_required"] = False

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "human decision fields are allowed only for human route" in error
        for error in errors
    )


def test_supported_route_cannot_carry_blank_human_question_field() -> None:
    value = _valid()
    value["claims"][0]["human_question"] = ""

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "human decision fields are allowed only for human route" in error
        for error in errors
    )


def test_supported_route_cannot_carry_suppression_reason() -> None:
    value = _valid()
    value["claims"][0]["suppression_reason"] = "Not applicable."

    errors, _ = MODULE.validate_ledger(value)

    assert any("suppression_reason is allowed only" in error for error in errors)


def test_supported_route_cannot_carry_unknown_reason() -> None:
    value = _valid()
    value["claims"][0]["unknown_reason"] = "Not applicable."

    errors, _ = MODULE.validate_ledger(value)

    assert any("unknown_reason is allowed only" in error for error in errors)


def test_unknown_route_rejects_negated_unknown_closure() -> None:
    value = _valid()
    value["claims"][1]["controlled_statement"] = (
        "Customer principal is not unknown; customer principal is protected."
    )

    errors, _ = MODULE.validate_ledger(value)

    assert any("unknown route cannot negate or close the unknown" in error for error in errors)


def test_traditional_unknown_route_rejects_negated_closure() -> None:
    value = _valid()
    value["claims"][1]["controlled_statement"] = (
        "客戶本金的保護狀態並非無法確定；本金已受保護。"
    )

    errors, _ = MODULE.validate_ledger(value)

    assert any("unknown route cannot negate or close the unknown" in error for error in errors)


def test_human_route_rejects_principal_protection_noun_form() -> None:
    value = _valid()
    value["claims"][2]["controlled_statement"] = (
        "Principal protection applies to this customer product."
    )

    errors, _ = MODULE.validate_ledger(value)

    assert any(
        "principal-protection wording requires supported product evidence"
        in error
        for error in errors
    )


def test_review_date_requires_hyphenated_iso_format() -> None:
    value = _valid()
    value["review_date"] = "20260730"

    errors, _ = MODULE.validate_ledger(value)

    assert "review_date: must use YYYY-MM-DD" in errors


def test_duplicate_json_keys_are_rejected(tmp_path: Path) -> None:
    ledger = tmp_path / "duplicate.json"
    ledger.write_text(
        '{"automated_launch_decision":"approved",'
        '"automated_launch_decision":"none"}',
        encoding="utf-8",
    )

    try:
        MODULE._load(ledger)
    except ValueError as error:
        assert "duplicate JSON key" in str(error)
    else:
        raise AssertionError("duplicate keys were accepted")


def test_product_fact_flag_must_match_subject_scope() -> None:
    value = _valid()
    value["claims"][0]["product_fact"] = True

    errors, _ = MODULE.validate_ledger(value)

    assert any("must be true exactly when" in error for error in errors)


def test_principal_protection_evasion_requires_product_scope() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = "Depositor principal is protected."

    errors, _ = MODULE.validate_ledger(value)

    assert any("principal-protection wording requires product scope" in error for error in errors)


def test_algorithmic_approval_evasion_is_rejected() -> None:
    value = _valid()
    value["claims"][0]["controlled_statement"] = (
        "The algorithm green-lighted deployment."
    )

    errors, _ = MODULE.validate_ledger(value)

    assert any("automated approval or action wording" in error for error in errors)


def test_source_scope_requires_accountable_classifier() -> None:
    value = _valid()
    del value["sources"][0]["scope_classified_by"]

    errors, _ = MODULE.validate_ledger(value)

    assert any("scope_classified_by" in error for error in errors)


def test_deep_json_fails_cleanly(tmp_path: Path) -> None:
    nested: object = "end"
    for _ in range(MODULE.MAX_DEPTH + 5):
        nested = {"next": nested}
    ledger = tmp_path / "deep.json"
    ledger.write_text(json.dumps(nested), encoding="utf-8")

    try:
        MODULE._load(ledger)
    except ValueError as error:
        assert "maximum nesting depth" in str(error)
    else:
        raise AssertionError("deep JSON was accepted")
