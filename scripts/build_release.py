#!/usr/bin/env python3
"""Build a deterministic, allowlisted product-risk-review-lite ZIP."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo


BASE_FILES = (
    ".gitattributes",
    ".github/workflows/ci.yml",
    ".gitignore",
    "PORTFOLIO_CASE_STUDY.md",
    "PORTFOLIO_CASE_STUDY.zh-CN.md",
    "README.md",
    "README.zh-CN.md",
    "RELEASE_CHECKLIST.md",
    "requirements-dev.txt",
    "SECURITY.md",
    "examples/claim-ledger.valid.json",
    "scripts/build_release.py",
    "skills/product-risk-review-lite/SKILL.md",
    "skills/product-risk-review-lite/agents/openai.yaml",
    "skills/product-risk-review-lite/assets/claim-ledger.template.json",
    "skills/product-risk-review-lite/references/claim-ledger-contract.md",
    "skills/product-risk-review-lite/references/control-contract.md",
    "skills/product-risk-review-lite/scripts/validate_claim_ledger.py",
    "tests/test_validate_claim_ledger.py",
)
LICENSE_FILES = ("LICENSE", "NOTICE")
ARCHIVE_ROOT = "product-risk-review-lite"


def build_release(
    root: Path,
    output: Path,
    *,
    allow_unlicensed_candidate: bool = False,
) -> tuple[str, int]:
    root = root.resolve()
    output = output.resolve()
    missing_license_files = [
        relative
        for relative in LICENSE_FILES
        if not (root / relative).is_file()
    ]
    if missing_license_files and not allow_unlicensed_candidate:
        raise ValueError(
            f"{missing_license_files[0]} is required for a public release; use "
            "--allow-unlicensed-candidate only for private review"
        )

    relative_files = list(BASE_FILES)
    relative_files.extend(
        relative
        for relative in LICENSE_FILES
        if (root / relative).is_file()
    )
    missing = [
        relative
        for relative in relative_files
        if not (root / relative).is_file()
    ]
    if missing:
        raise ValueError(f"missing allowlisted file: {missing[0]}")

    output.parent.mkdir(parents=True, exist_ok=True)
    if output.is_dir():
        raise ValueError("output must be a ZIP file, not a directory")

    with ZipFile(output, "w", compression=ZIP_STORED) as archive:
        for relative in sorted(relative_files):
            data = (root / relative).read_bytes()
            # Every allowlisted release file is textual. Normalize checkout
            # line endings so Windows and Linux produce the same archive.
            data = data.replace(b"\r\n", b"\n")
            info = ZipInfo(f"{ARCHIVE_ROOT}/{relative}")
            info.date_time = (1980, 1, 1, 0, 0, 0)
            # Avoid host-OS and zlib-version drift in the release digest.
            info.create_system = 3
            info.compress_type = ZIP_STORED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    return digest, output.stat().st_size


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist") / "product-risk-review-lite.zip",
    )
    parser.add_argument(
        "--allow-unlicensed-candidate",
        action="store_true",
        help="Build a private review candidate that is not publishable.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        digest, size = build_release(
            args.root,
            args.output,
            allow_unlicensed_candidate=args.allow_unlicensed_candidate,
        )
    except ValueError as error:
        print(f"RELEASE BLOCKED: {error}", file=sys.stderr)
        return 1

    print(f"release ZIP: {args.output.resolve()}")
    print(f"bytes: {size}")
    print(f"sha256: {digest}")
    if args.allow_unlicensed_candidate and any(
        not (args.root / relative).is_file()
        for relative in LICENSE_FILES
    ):
        print("status: private review candidate; publication prohibited")
    else:
        print("status: licensed release artifact")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
