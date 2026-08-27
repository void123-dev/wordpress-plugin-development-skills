#!/usr/bin/env python3
"""Validate the repository's Agent Skills without third-party dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
EXPECTED_SKILLS = {
    "php-quality-gate",
    "wordpress-code-review",
    "wordpress-performance",
    "wordpress-plugin-development",
    "wordpress-security",
}
PROJECT_MARKERS = (
    "0.9.5",
    "Alexim\\AdminSearchEverywhere",
    "LSPD_",
    "alexim/advanced-admin-search",
    "PHPStan level 5",
)
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def error(message: str, errors: list[str]) -> None:
    """Collect one validation error."""
    errors.append(message)


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    """Parse the intentionally flat YAML frontmatter used by this repository."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        error(f"{path.relative_to(ROOT)}: missing opening frontmatter delimiter", errors)
        return {}

    try:
        frontmatter, _body = text[4:].split("\n---\n", 1)
    except ValueError:
        error(f"{path.relative_to(ROOT)}: missing closing frontmatter delimiter", errors)
        return {}

    values: dict[str, str] = {}
    for line_number, line in enumerate(frontmatter.splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            error(f"{path.relative_to(ROOT)}:{line_number}: invalid YAML field", errors)
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if not key or not value:
            error(f"{path.relative_to(ROOT)}:{line_number}: empty YAML key or value", errors)
            continue
        if key in values:
            error(f"{path.relative_to(ROOT)}:{line_number}: duplicate YAML key '{key}'", errors)
        values[key] = value

    for required in ("name", "description"):
        if required not in values:
            error(f"{path.relative_to(ROOT)}: missing '{required}' frontmatter field", errors)
    return values


def validate_links(path: Path, errors: list[str]) -> None:
    """Verify local Markdown link targets."""
    text = path.read_text(encoding="utf-8")
    for raw_target in LINK_PATTERN.findall(text):
        target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        relative_target = target.split("#", 1)[0]
        resolved = (path.parent / relative_target).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            error(f"{path.relative_to(ROOT)}: link escapes repository: {target}", errors)
            continue
        if not resolved.exists():
            error(f"{path.relative_to(ROOT)}: broken local link: {target}", errors)


def main() -> int:
    """Run all repository checks."""
    errors: list[str] = []
    actual_skills = {path.name for path in SKILLS_ROOT.iterdir() if path.is_dir()}

    if actual_skills != EXPECTED_SKILLS:
        error(
            f"skills/: expected {sorted(EXPECTED_SKILLS)}, found {sorted(actual_skills)}",
            errors,
        )

    seen_names: set[str] = set()
    for folder_name in sorted(EXPECTED_SKILLS):
        skill_dir = SKILLS_ROOT / folder_name
        skill_path = skill_dir / "SKILL.md"
        reference_path = skill_dir / "references" / "admin-search-everywhere.md"

        if not skill_path.is_file():
            error(f"skills/{folder_name}: missing SKILL.md", errors)
            continue
        if not reference_path.is_file():
            error(f"skills/{folder_name}: missing project reference", errors)

        frontmatter = parse_frontmatter(skill_path, errors)
        skill_name = frontmatter.get("name", "")
        if skill_name and not NAME_PATTERN.fullmatch(skill_name):
            error(f"{skill_path.relative_to(ROOT)}: invalid Skill name '{skill_name}'", errors)
        if skill_name != folder_name:
            error(f"{skill_path.relative_to(ROOT)}: name must match folder '{folder_name}'", errors)
        if skill_name in seen_names:
            error(f"{skill_path.relative_to(ROOT)}: duplicate Skill name '{skill_name}'", errors)
        seen_names.add(skill_name)

        universal_text = skill_path.read_text(encoding="utf-8")
        for marker in PROJECT_MARKERS:
            if marker in universal_text:
                error(f"{skill_path.relative_to(ROOT)}: project marker leaked: {marker}", errors)

        if reference_path.is_file():
            reference_text = reference_path.read_text(encoding="utf-8")
            if "Verify this snapshot" not in reference_text:
                error(f"{reference_path.relative_to(ROOT)}: missing drift warning", errors)

    for markdown_path in ROOT.rglob("*.md"):
        if ".git" not in markdown_path.parts:
            validate_links(markdown_path, errors)

    if errors:
        print("Repository validation failed:")
        for issue in errors:
            print(f"- {issue}")
        return 1

    print(f"Repository validation passed for {len(EXPECTED_SKILLS)} Skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
