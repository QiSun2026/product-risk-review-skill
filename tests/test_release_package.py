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
EXPECTED_HASH_PATTERN = re.compile(
    r"## v0\.1\.1 candidate.*?SHA-256: "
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


def test_release_matches_recorded_v011_digest(tmp_path: Path) -> None:
    record = (ROOT / "RELEASE_HASHES.md").read_text(encoding="utf-8")
    match = EXPECTED_HASH_PATTERN.search(record)
    assert match is not None

    digest, size = MODULE.build_release(ROOT, tmp_path / "release.zip")

    assert digest == match.group(1)
    assert f"- Bytes: `{size}`" in record


def test_public_tree_has_no_private_path_or_authenticated_chat_record() -> None:
    excluded_parts = {".git", ".pytest_cache", "__pycache__", "dist"}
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
