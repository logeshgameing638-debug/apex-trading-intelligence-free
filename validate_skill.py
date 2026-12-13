#!/usr/bin/env python3
"""Lightweight local validator for the APEX Agent Skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def main() -> None:
    if not SKILL.is_file():
        fail("SKILL.md is missing")

    text = SKILL.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")

    parts = text.split("---\n", 2)
    if len(parts) < 3:
        fail("Could not find closing frontmatter delimiter")
    frontmatter = parts[1]

    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.M)
    description_match = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    if not name_match:
        fail("Required frontmatter field 'name' is missing or invalid")
    if not description_match or not description_match.group(1).strip():
        fail("Required frontmatter field 'description' is missing or empty")

    name = name_match.group(1)
    if len(name) > 64 or name.startswith("-") or name.endswith("-") or "--" in name:
        fail("Skill name violates basic length/hyphen rules")
    if name != ROOT.name:
        fail(f"Skill name '{name}' must match folder name '{ROOT.name}'")
    if len(description_match.group(1)) > 1024:
        fail("Description exceeds 1024 characters")

    required = [
        ROOT / "README.md",
        ROOT / "BUILD_PROMPT.md",
        ROOT / "references" / "strategy-catalog.md",
        ROOT / "references" / "risk-framework.md",
        ROOT / "references" / "output-contract.md",
        ROOT / "references" / "live-future-vision.md",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        fail("Missing package files: " + ", ".join(missing))

    if "## Live Future Vision Engine (specialist 11)" not in text:
        fail("Live Future Vision Engine module is missing from SKILL.md")
    if "## Live Future Vision Engine (required specialist 11)" not in (ROOT / "BUILD_PROMPT.md").read_text(encoding="utf-8"):
        fail("Live Future Vision Engine build instructions are missing")

    print(f"OK: {name} metadata, Live Future Vision Engine and package files found")
    print("Note: this is a lightweight check, not the full Agent Skills specification validator.")


if __name__ == "__main__":
    main()
