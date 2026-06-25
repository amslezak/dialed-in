#!/usr/bin/env python3
"""Bump the VERSION file for a skill (semver: patch | minor | major).

Usage:
    python3 scripts/bump-version.py [skill] {patch|minor|major}

If skill is omitted and exactly one skill folder exists under skills/,
that one is bumped automatically. Otherwise SKILL= must be set explicitly.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
VALID_PARTS = ("patch", "minor", "major")


def resolve_skill(name: str | None) -> Path:
    if name:
        path = SKILLS_DIR / name
        if not path.is_dir():
            sys.exit(f"error: skill not found: skills/{name}")
        return path
    skills = [p for p in SKILLS_DIR.iterdir() if p.is_dir()]
    if len(skills) == 1:
        return skills[0]
    if not skills:
        sys.exit("error: no skills found under skills/")
    names = ", ".join(p.name for p in skills)
    sys.exit(f"error: multiple skills found ({names}). pass SKILL=name explicitly.")


def bump(version: str, part: str) -> str:
    m = SEMVER_RE.match(version)
    if not m:
        sys.exit(f"error: VERSION is not valid semver: {version!r}")
    major, minor, patch = (int(x) for x in m.groups())
    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    elif part == "patch":
        patch += 1
    else:
        sys.exit(f"error: unknown bump part {part!r}. use one of: {VALID_PARTS}")
    return f"{major}.{minor}.{patch}"


def main() -> int:
    args = sys.argv[1:]
    if not args:
        sys.exit("usage: bump-version.py [skill] {patch|minor|major}")

    if args[-1] not in VALID_PARTS:
        sys.exit(f"error: last arg must be one of {VALID_PARTS}, got {args[-1]!r}")
    part = args[-1]
    skill_name = args[0] if len(args) > 1 else None

    skill_dir = resolve_skill(skill_name)
    version_file = skill_dir / "VERSION"
    if not version_file.is_file():
        sys.exit(f"error: {version_file.relative_to(REPO_ROOT)} not found")

    old = version_file.read_text(encoding="utf-8").strip()
    new = bump(old, part)
    version_file.write_text(new + "\n", encoding="utf-8")
    print(f"{skill_dir.relative_to(REPO_ROOT)}: {old} -> {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
