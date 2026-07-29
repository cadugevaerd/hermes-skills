#!/usr/bin/env python3
"""Deterministic offline checks for the public Hermes skills tap."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MANIFEST = ROOT / "source-manifest.json"
SECRET_PATTERNS = (
    re.compile(r"sk-[A-Za-z0-9_-]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
)

def fail(message: str) -> None:
    raise AssertionError(message)

def parse_frontmatter(text: str, path: Path) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail(f"{path}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        fail(f"{path}: unterminated YAML frontmatter")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    for required in ("name", "description"):
        if not fields.get(required):
            fail(f"{path}: missing {required}")
    return fields


def bundle_sha256(directory: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(candidate for candidate in directory.rglob("*") if candidate.is_file()):
        relative = path.relative_to(directory).as_posix().encode("utf-8")
        digest.update(len(relative).to_bytes(4, "big"))
        digest.update(relative)
        digest.update(path.read_bytes())
    return digest.hexdigest()


def main() -> int:
    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))["skills"]
    declared = {item["name"]: item for item in entries}
    discovered = sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    names = {p.name for p in discovered}
    if names != set(declared):
        fail("source-manifest skill set differs from skills/ layout")
    for directory in discovered:
        path = directory / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(text, path)
        if frontmatter["name"] != directory.name:
            fail(f"{path}: frontmatter name differs from directory slug")
        item = declared[directory.name]
        got = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if got != item["tap_sha256"]:
            fail(f"{path}: tap_sha256 mismatch")
        if bundle_sha256(directory) != item["tap_bundle_sha256"]:
            fail(f"{directory}: tap_bundle_sha256 mismatch")
        for candidate in directory.rglob("*"):
            if not candidate.is_file():
                continue
            body = candidate.read_text(encoding="utf-8", errors="replace")
            if any(pattern.search(body) for pattern in SECRET_PATTERNS):
                fail(f"{candidate}: secret-like token detected")
    print(f"tap=PASS skills={len(discovered)}")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"tap=NO-GO reason={exc}", file=sys.stderr)
        raise SystemExit(1)
