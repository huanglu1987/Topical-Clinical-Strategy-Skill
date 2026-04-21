#!/usr/bin/env python3
"""Lightweight repository-owned validation for the topical strategy skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "topical-clinical-strategy"

REQUIRED_PATHS = [
    SKILL_DIR / "SKILL.md",
    SKILL_DIR / "agents" / "openai.yaml",
    SKILL_DIR / "references" / "source-map.md",
    SKILL_DIR / "references" / "workflow.md",
    SKILL_DIR / "references" / "regulatory" / "clinical-design-core.md",
    SKILL_DIR / "references" / "indications" / "warts.md",
    SKILL_DIR
    / "references"
    / "worked-examples"
    / "warts-cutaneous-genital-branching-cn.md",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_required_paths() -> None:
    for path in REQUIRED_PATHS:
        if not path.exists():
            fail(f"missing required path: {path.relative_to(ROOT)}")


def validate_skill_frontmatter() -> None:
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md is missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md frontmatter is not closed")
    frontmatter = text[4:end]
    for key in ("name:", "description:"):
        if key not in frontmatter:
            fail(f"SKILL.md frontmatter missing {key}")


def validate_internal_links() -> None:
    missing = []
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^)]+)\)", text):
            link = match.group(1)
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_text = link.split("#", 1)[0]
            if not target_text:
                continue
            target = (path.parent / target_text).resolve()
            if not target.exists():
                missing.append((path.relative_to(ROOT), link))
    if missing:
        for source, link in missing:
            print(f"missing link: {source} -> {link}", file=sys.stderr)
        fail("internal markdown links are broken")


def validate_public_distribution_hygiene() -> None:
    forbidden_patterns = [
        re.compile("/" + "Users/"),
        re.compile(r"505b\(2\).*\.csv"),
        re.compile("皮肤" + "庞|生殖器" + "庞"),
    ]
    for path in ROOT.rglob("*"):
        if path.is_dir() or ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in forbidden_patterns:
            if pattern.search(text):
                fail(f"public-distribution hygiene check failed in {path.relative_to(ROOT)}")


def main() -> None:
    validate_required_paths()
    validate_skill_frontmatter()
    validate_internal_links()
    validate_public_distribution_hygiene()
    print("skill structure validation passed")


if __name__ == "__main__":
    main()
