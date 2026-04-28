#!/usr/bin/env python3
"""Build skill zip artifacts for Claude.ai installation.

Lints SKILL.md frontmatter and zips each skill folder under skills/ into
dist/<skill-name>-v<version>.zip. Drag the resulting zip into Claude.ai.

Usage:
    python3 scripts/build-skill.py            # build all skills
    python3 scripts/build-skill.py <name>     # build one skill
    python3 scripts/build-skill.py --lint     # lint only, no zip
"""

from __future__ import annotations

import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
DIST_DIR = REPO_ROOT / "dist"

DESCRIPTION_LIMIT = 1024
EXCLUDE_PATTERNS = (".DS_Store", ".swp", ".swo", "~")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[\w.]+)?$")


class LintError(Exception):
    pass


def parse_frontmatter(skill_md: Path) -> dict[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise LintError(f"{skill_md.relative_to(REPO_ROOT)}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise LintError(f"{skill_md.relative_to(REPO_ROOT)}: unterminated frontmatter")
    body = text[4:end]
    fields: dict[str, str] = {}
    for line in body.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def lint_skill(skill_dir: Path) -> tuple[str, str]:
    """Return (name, version). Raises LintError on failure."""
    name = skill_dir.name

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        raise LintError(f"{skill_dir.relative_to(REPO_ROOT)}: SKILL.md not found")

    version_file = skill_dir / "VERSION"
    if not version_file.is_file():
        raise LintError(f"{skill_dir.relative_to(REPO_ROOT)}: VERSION file not found")
    version = version_file.read_text(encoding="utf-8").strip()
    if not SEMVER_RE.match(version):
        raise LintError(
            f"{version_file.relative_to(REPO_ROOT)}: '{version}' is not valid semver "
            "(expected MAJOR.MINOR.PATCH)"
        )

    fm = parse_frontmatter(skill_md)

    if "name" not in fm:
        raise LintError(f"{skill_md.relative_to(REPO_ROOT)}: frontmatter missing 'name'")
    if fm["name"] != name:
        raise LintError(
            f"{skill_md.relative_to(REPO_ROOT)}: frontmatter name '{fm['name']}' "
            f"does not match folder name '{name}'"
        )

    if "description" not in fm:
        raise LintError(f"{skill_md.relative_to(REPO_ROOT)}: frontmatter missing 'description'")
    desc_len = len(fm["description"])
    if desc_len > DESCRIPTION_LIMIT:
        raise LintError(
            f"{skill_md.relative_to(REPO_ROOT)}: description is {desc_len} chars "
            f"(limit {DESCRIPTION_LIMIT})"
        )

    print(f"  lint: name={name} version={version} description={desc_len}/{DESCRIPTION_LIMIT} chars")
    return name, version


def should_exclude(path: Path) -> bool:
    name = path.name
    return any(name == p or name.endswith(p) for p in EXCLUDE_PATTERNS) or name == "VERSION"


def build_zip(skill_dir: Path, name: str, version: str) -> Path:
    DIST_DIR.mkdir(exist_ok=True)
    zip_path = DIST_DIR / f"{name}-v{version}.zip"

    files_added = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for entry in sorted(skill_dir.rglob("*")):
            if not entry.is_file():
                continue
            if should_exclude(entry):
                continue
            arcname = Path(name) / entry.relative_to(skill_dir)
            zf.write(entry, arcname)
            files_added += 1

    size_kb = zip_path.stat().st_size / 1024
    print(f"  built: {zip_path.relative_to(REPO_ROOT)} ({files_added} files, {size_kb:.1f} KB)")

    latest_path = DIST_DIR / f"{name}-latest.zip"
    shutil.copy2(zip_path, latest_path)
    print(f"  latest: {latest_path.relative_to(REPO_ROOT)} (drag this for live iteration)")

    return zip_path


def list_zip(zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            print(f"    {info.filename} ({info.file_size} bytes)")


def discover_skills(target: str | None) -> list[Path]:
    if not SKILLS_DIR.is_dir():
        raise LintError(f"skills/ directory not found at {SKILLS_DIR}")
    if target:
        path = SKILLS_DIR / target
        if not path.is_dir():
            raise LintError(f"skill not found: skills/{target}")
        return [path]
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())


def main() -> int:
    args = sys.argv[1:]
    lint_only = "--lint" in args
    args = [a for a in args if a != "--lint"]
    target = args[0] if args else None

    try:
        skills = discover_skills(target)
    except LintError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if not skills:
        print("no skills found under skills/")
        return 1

    failed = 0
    for skill_dir in skills:
        rel = skill_dir.relative_to(REPO_ROOT)
        print(f"{rel}:")
        try:
            name, version = lint_skill(skill_dir)
            if not lint_only:
                zip_path = build_zip(skill_dir, name, version)
                list_zip(zip_path)
        except LintError as exc:
            print(f"  FAIL: {exc}", file=sys.stderr)
            failed += 1

    if failed:
        print(f"\n{failed} skill(s) failed", file=sys.stderr)
        return 1
    print("\nok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
