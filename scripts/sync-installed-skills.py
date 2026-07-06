#!/usr/bin/env python3
"""Sync locally installed personal Codex skills into this repository."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


IGNORED_NAMES = {".DS_Store", "__pycache__"}


def default_source() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        return Path(codex_home).expanduser() / "skills"
    return Path.home() / ".codex" / "skills"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def ignore_names(_directory: str, names: list[str]) -> set[str]:
    ignored = set()
    for name in names:
        if name in IGNORED_NAMES or name.endswith(".pyc"):
            ignored.add(name)
    return ignored


def find_skills(source: Path, include_system: bool) -> list[Path]:
    if not source.exists():
        raise SystemExit(f"Source directory does not exist: {source}")

    skills: list[Path] = []
    for child in sorted(source.iterdir(), key=lambda path: path.name.lower()):
        if not child.is_dir():
            continue
        if child.name.startswith(".") and not include_system:
            continue
        if (child / "SKILL.md").is_file():
            skills.append(child)
    return skills


def sync_skill(skill_dir: Path, destination_root: Path, dry_run: bool) -> None:
    destination = destination_root / skill_dir.name
    if dry_run:
        action = "update" if destination.exists() else "add"
        print(f"{action}: {skill_dir} -> {destination}")
        return

    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(skill_dir, destination, ignore=ignore_names)
    print(f"synced: {skill_dir.name}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Copy locally installed personal Codex skills into this repository."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=default_source(),
        help="Installed skills directory. Defaults to $CODEX_HOME/skills or ~/.codex/skills.",
    )
    parser.add_argument(
        "--destination",
        type=Path,
        default=repo_root() / "skills",
        help="Repository skills directory. Defaults to ./skills.",
    )
    parser.add_argument(
        "--include-system",
        action="store_true",
        help="Also sync dot-prefixed/system skill directories.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be synced without changing files.",
    )
    args = parser.parse_args()

    source = args.source.expanduser().resolve()
    destination = args.destination.expanduser().resolve()

    if source == destination:
        raise SystemExit("Source and destination are the same directory; refusing to sync.")

    skills = find_skills(source, args.include_system)
    if not skills:
        print(f"No skills found in {source}")
        return 0

    if not args.dry_run:
        destination.mkdir(parents=True, exist_ok=True)

    for skill in skills:
        sync_skill(skill, destination, args.dry_run)

    print(f"Done. {len(skills)} skill(s) {'would be synced' if args.dry_run else 'synced'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
