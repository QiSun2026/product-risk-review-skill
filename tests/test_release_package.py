from __future__ import annotations

import importlib.util
import re
import shutil
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "build_release.py"
SPEC = importlib.util.spec_from_file_location("build_release", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
CURRENT_MAIN_HASH_PATTERN = re.compile(
    r"## Current main documentation snapshot.*?SHA-256: "
    r"`([0-9a-f]{64})`",
    re.DOTALL,
)


def test_unlicensed_public_release_is_blocked(tmp_path: Path) -> None:
    unlicensed_root = tmp_path / "unlicensed"
    for relative in MODULE.BASE_FILES:
        source = ROOT / relative
        destination = unlicensed_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)

    try:
        MODULE.build_release(unlicensed_root, tmp_path / "release.zip")
    except ValueError as error:
        assert "LICENSE is required" in str(error)
    else:
        raise AssertionError("unlicensed public release was accepted")


def test_licensed_release_is_deterministic_and_allowlisted(
    tmp_path: Path,
) -> None:
    first = tmp_path / "first.zip"
    second = tmp_path / "second.zip"

    first_hash, first_size = MODULE.build_release(ROOT, first)
    second_hash, second_size = MODULE.build_release(ROOT, second)

    assert first_hash == second_hash
    assert first_size == second_size
    with ZipFile(first) as archive:
        names = archive.namelist()
        members = archive.infolist()
    assert all("__pycache__" not in name for name in names)
    assert all(".pytest_cache" not in name for name in names)
    assert all(member.create_system == 3 for member in members)
    assert all(member.compress_type == ZIP_STORED for member in members)
    assert set(names) == {
        f"{MODULE.ARCHIVE_ROOT}/{relative}"
        for relative in (*MODULE.BASE_FILES, *MODULE.LICENSE_FILES)
    }


def test_release_normalizes_windows_line_endings(tmp_path: Path) -> None:
    alternate_root = tmp_path / "crlf-checkout"
    for relative in (*MODULE.BASE_FILES, *MODULE.LICENSE_FILES):
        source = ROOT / relative
        destination = alternate_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        data = source.read_bytes().replace(b"\r\n", b"\n")
        destination.write_bytes(data.replace(b"\n", b"\r\n"))

    canonical_hash, canonical_size = MODULE.build_release(
        ROOT,
        tmp_path / "canonical.zip",
    )
    alternate_hash, alternate_size = MODULE.build_release(
        alternate_root,
        tmp_path / "alternate.zip",
    )

    assert alternate_hash == canonical_hash
    assert alternate_size == canonical_size


def test_current_main_matches_recorded_documentation_snapshot_digest(
    tmp_path: Path,
) -> None:
    record = (ROOT / "RELEASE_HASHES.md").read_text(encoding="utf-8")
    match = CURRENT_MAIN_HASH_PATTERN.search(record)
    assert match is not None

    digest, size = MODULE.build_release(ROOT, tmp_path / "release.zip")

    assert digest == match.group(1)
    assert f"- Bytes: `{size}`" in record


def test_v012_release_record_remains_immutable() -> None:
    record = (ROOT / "RELEASE_HASHES.md").read_text(encoding="utf-8")

    assert "- Bytes: `86657`" in record
    assert (
        "- SHA-256: "
        "`99d9e2331d7064b8f1788c7add26190585c4bbd1861d9c868ca0a6fbce135bc0`"
        in record
    )


def test_public_tree_has_no_private_path_or_authenticated_chat_record() -> None:
    excluded_parts = {
        ".git",
        ".pytest_cache",
        ".pytest-tmp",
        ".venv",
        "__pycache__",
        "dist",
    }
    forbidden = (
        "claude" + ".ai/chat/",
        "C:" + "\\Users\\",
        "/" + "Users/",
        "/" + "home/",
        "." + "codex/",
    )

    for path in ROOT.rglob("*"):
        if not path.is_file() or excluded_parts.intersection(path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        assert not any(marker in text for marker in forbidden), path


def test_packaged_readme_uses_public_hash_record_url() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "](RELEASE_HASHES.md)" not in readme
    assert (
        "https://github.com/QiSun2026/product-risk-review-skill/"
        "blob/main/RELEASE_HASHES.md"
    ) in readme


def test_public_display_name_is_consistent() -> None:
    display_name = "RiskFirewall AI — Product Risk Review"
    descriptor = "Complex Instruments · Second Line"
    public_documents = (
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "PORTFOLIO_CASE_STUDY.md",
        ROOT / "PORTFOLIO_CASE_STUDY.zh-CN.md",
        ROOT / "skills/product-risk-review-lite/SKILL.md",
        ROOT / "skills/product-risk-review-lite/agents/openai.yaml",
        ROOT / "NOTICE",
    )
    for path in public_documents:
        text = path.read_text(encoding="utf-8")
        assert display_name in text, path

    for path in public_documents[:5]:
        text = path.read_text(encoding="utf-8")
        assert descriptor in text, path

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    chinese = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
    assert "$product-risk-review-lite" in readme
    assert "$product-risk-review-lite" in chinese
    assert "Product Risk Review Lite" not in readme
    assert "Product Risk Review Lite" not in chinese


def test_public_portfolio_copy_preserves_case_boundaries() -> None:
    english = (ROOT / "PORTFOLIO_CASE_STUDY.md").read_text(
        encoding="utf-8"
    )
    chinese = (ROOT / "PORTFOLIO_CASE_STUDY.zh-CN.md").read_text(
        encoding="utf-8"
    )
    for text in (english, chinese):
        assert "Bybit RWA Earn / PDO" in text
        assert "Pendle Earn / sUSDe" in text
        assert "llm_used: false" in text
        assert "provider-attested" in text
        assert "automated" in text.lower() or "自动" in text
    assert "not a Bybit internal review" in english
    assert "不是 Bybit 内部审查" in chinese
