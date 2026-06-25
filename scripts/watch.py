#!/usr/bin/env python3
"""Watch skill files and rebuild on save (stdlib polling, no deps).

Usage:
    python3 scripts/watch.py [skill]

Polls every 0.5s. Watches SKILL.md, VERSION, and any other .md or .yaml
files in each skill folder. Triggers build-skill.py for any skill that
changed. Ctrl+C to stop.
"""

from __future__ import annotations

import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
BUILDER = REPO_ROOT / "scripts" / "build-skill.py"
POLL_INTERVAL = 0.5
WATCH_GLOBS = ("*.md", "VERSION", "*.yaml", "*.yml", "*.json")


def stamp() -> str:
    return datetime.now().strftime("%H:%M:%S")


def discover_skills(target: str | None) -> list[Path]:
    if target:
        path = SKILLS_DIR / target
        if not path.is_dir():
            sys.exit(f"error: skill not found: skills/{target}")
        return [path]
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())


def watched_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for pattern in WATCH_GLOBS:
        files.extend(skill_dir.rglob(pattern))
    return files


def snapshot(skill_dir: Path) -> dict[Path, float]:
    snap: dict[Path, float] = {}
    for f in watched_files(skill_dir):
        try:
            snap[f] = f.stat().st_mtime
        except FileNotFoundError:
            continue
    return snap


def build(skill_name: str) -> None:
    print(f"[{stamp()}] {skill_name}: changed -> building...")
    result = subprocess.run(
        ["python3", str(BUILDER), skill_name],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        for line in result.stdout.strip().splitlines():
            print(f"[{stamp()}]   {line}")
    else:
        print(f"[{stamp()}]   BUILD FAILED")
        for line in (result.stdout + result.stderr).strip().splitlines():
            print(f"[{stamp()}]   {line}")


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else None
    skills = discover_skills(target)
    if not skills:
        sys.exit("error: no skills found under skills/")

    snapshots = {p: snapshot(p) for p in skills}
    for p in skills:
        print(f"[{stamp()}] watching: {p.relative_to(REPO_ROOT)}")
    print(f"[{stamp()}] running initial build...")
    for p in skills:
        build(p.name)
    print(f"[{stamp()}] watching for changes (Ctrl+C to stop)")

    try:
        while True:
            time.sleep(POLL_INTERVAL)
            for skill_dir in skills:
                current = snapshot(skill_dir)
                if current != snapshots[skill_dir]:
                    snapshots[skill_dir] = current
                    build(skill_dir.name)
    except KeyboardInterrupt:
        print(f"\n[{stamp()}] stopped")
        return 0


if __name__ == "__main__":
    sys.exit(main())
