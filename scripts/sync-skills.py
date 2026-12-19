#!/usr/bin/env python3
"""Flatten library skills and sync them into a user skills directory."""

from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import sys
from pathlib import Path

try:
    from rich import box
    from rich.console import Console
    from rich.table import Table
    from rich.text import Text
except ImportError as error:  # pragma: no cover - environment setup
    raise SystemExit(
        "Rich is required to render the sync table. Run: make deps"
    ) from error


SKIP_FILE_NAMES = {".DS_Store", ".gitkeep"}
DEFAULT_DEST = Path.home() / ".agents" / "skills"
ACTION_STYLES = {
    "added": "green",
    "overwritten": "yellow",
    "unchanged": "dim",
    "conflict": "red",
}
ACTION_FROM_PLAN = {
    "install": "added",
    "overwrite": "overwritten",
    "unchanged": "unchanged",
}


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Flatten skills from library/skills and sync each skill directory "
            "into ~/.agents/skills/<skill-name>/."
        )
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=repo_root() / "library" / "skills",
        help="Nested skills tree to flatten. Default: <repo>/library/skills",
    )
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="Flat skills directory to update. Default: ~/.agents/skills",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite destination skills that differ from the library copy.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report planned actions without writing files.",
    )
    return parser.parse_args(argv)


def is_skill_dir(path: Path) -> bool:
    return path.is_dir() and (path / "SKILL.md").is_file()


def discover_skills(source: Path) -> list[Path]:
    if not source.is_dir():
        raise FileNotFoundError(f"Skill source does not exist: {source}")

    skills: list[Path] = []
    for dirpath, dirnames, _filenames in os.walk(source):
        current = Path(dirpath)
        dirnames[:] = [name for name in dirnames if name not in {".git", "__pycache__"}]
        if is_skill_dir(current):
            skills.append(current)
            dirnames[:] = []
    skills.sort(key=lambda path: path.relative_to(source).as_posix())
    return skills


def skill_name(skill_dir: Path) -> str:
    name = skill_dir.name
    if name in {"", ".", ".."} or "/" in name or os.sep in name:
        raise ValueError(f"Invalid skill directory name: {skill_dir}")
    return name


def iter_skill_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(skill_dir):
        dirnames[:] = [name for name in dirnames if name not in {".git", "__pycache__"}]
        for filename in filenames:
            if filename in SKIP_FILE_NAMES:
                continue
            files.append(Path(dirpath) / filename)
    files.sort()
    return files


def relative_files(skill_dir: Path) -> dict[str, Path]:
    mapping: dict[str, Path] = {}
    for path in iter_skill_files(skill_dir):
        mapping[path.relative_to(skill_dir).as_posix()] = path
    return mapping


def trees_equal(source: Path, dest: Path) -> bool:
    if dest.is_symlink() or not dest.is_dir():
        return False

    source_files = relative_files(source)
    dest_files = relative_files(dest)
    if source_files.keys() != dest_files.keys():
        return False

    for relative, source_file in source_files.items():
        dest_file = dest_files[relative]
        if dest_file.is_symlink() or not dest_file.is_file():
            return False
        if not filecmp.cmp(source_file, dest_file, shallow=False):
            return False
        if (source_file.stat().st_mode & 0o111) != (dest_file.stat().st_mode & 0o111):
            return False
    return True


def copy_skill(source: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.is_dir():
        shutil.rmtree(dest)
    shutil.copytree(
        source,
        dest,
        ignore=shutil.ignore_patterns(*SKIP_FILE_NAMES, "__pycache__"),
        symlinks=False,
    )


def find_source_conflicts(skills: list[Path]) -> dict[str, list[Path]]:
    grouped: dict[str, list[Path]] = {}
    for skill in skills:
        grouped.setdefault(skill_name(skill), []).append(skill)
    return {name: paths for name, paths in grouped.items() if len(paths) > 1}


def display_path(path: Path) -> str:
    resolved = path.expanduser()
    try:
        relative = resolved.resolve().relative_to(Path.home())
    except (OSError, ValueError):
        return str(resolved)
    return f"~/{relative.as_posix()}"


def console_for(stream) -> Console:
    width = shutil.get_terminal_size(fallback=(100, 24)).columns
    return Console(file=stream, highlight=False, soft_wrap=False, width=width)


def action_text(action: str) -> Text:
    return Text(action, style=ACTION_STYLES.get(action, ""))


def print_table(
    headers: tuple[str, ...],
    rows: list[tuple[str, ...]],
    action_index: int | None = None,
    stream=None,
    caption: str | None = None,
    nowrap_headers: tuple[str, ...] = (),
) -> None:
    stream = sys.stdout if stream is None else stream
    table = Table(
        box=box.SIMPLE_HEAD,
        header_style="bold",
        pad_edge=False,
        expand=False,
        caption=caption,
        caption_style="dim",
    )
    nowrap = set(nowrap_headers)
    if action_index is not None:
        nowrap.add(headers[action_index])
    for header in headers:
        table.add_column(
            header,
            overflow="fold",
            no_wrap=header in nowrap,
        )

    for row in rows:
        cells: list[str | Text] = list(row)
        if action_index is not None:
            cells[action_index] = action_text(row[action_index])
        table.add_row(*cells)

    console_for(stream).print(table)


def describe_dest_conflict(source: Path, dest: Path) -> str:
    if dest.is_symlink():
        return f"{dest} is a symlink"
    if dest.is_file():
        return f"{dest} is a file"
    if not dest.is_dir():
        return f"{dest} exists and is not a skill directory"

    source_files = set(relative_files(source))
    dest_files = set(relative_files(dest))
    missing = sorted(source_files - dest_files)
    extra = sorted(dest_files - source_files)
    changed = sorted(
        relative
        for relative in source_files & dest_files
        if not filecmp.cmp(source / relative, dest / relative, shallow=False)
        or ((source / relative).stat().st_mode & 0o111)
        != ((dest / relative).stat().st_mode & 0o111)
    )

    details: list[str] = []
    if changed:
        details.append("changed: " + ", ".join(changed))
    if missing:
        details.append("missing: " + ", ".join(missing))
    if extra:
        details.append("extra: " + ", ".join(extra))
    if not details:
        details.append("destination differs from the library copy")
    return "; ".join(details)


def sync_skills(
    source: Path,
    dest: Path,
    force: bool,
    dry_run: bool,
) -> int:
    skills = discover_skills(source)
    source_conflicts = find_source_conflicts(skills)
    if source_conflicts:
        console_for(sys.stderr).print("Source skill names collide after flattening:")
        rows = [
            (name, ", ".join(display_path(path) for path in paths))
            for name, paths in sorted(source_conflicts.items())
        ]
        print_table(("Skill", "Sources"), rows, stream=sys.stderr, nowrap_headers=("Skill",))
        return 1

    if not skills:
        print(f"No skills with SKILL.md found under {source}")
        return 0

    planned: list[tuple[str, Path, Path, str]] = []
    dest_conflicts: list[tuple[str, Path, str]] = []

    for skill in skills:
        name = skill_name(skill)
        target = dest / name
        if not target.exists() and not target.is_symlink():
            planned.append(("install", skill, target, "destination is missing"))
            continue
        if trees_equal(skill, target):
            planned.append(("unchanged", skill, target, "already in sync"))
            continue
        reason = describe_dest_conflict(skill, target)
        if force:
            planned.append(("overwrite", skill, target, reason))
        else:
            dest_conflicts.append((name, target, reason))

    if dest_conflicts:
        console_for(sys.stderr).print(
            f"Destination conflicts in {display_path(dest)}. "
            "Re-run with --force to overwrite:"
        )
        rows = [
            ("conflict", name, reason)
            for name, _target, reason in dest_conflicts
        ]
        print_table(
            ("Action", "Skill", "Detail"),
            rows,
            action_index=0,
            stream=sys.stderr,
            nowrap_headers=("Skill",),
        )
        return 1

    if not dry_run:
        dest.mkdir(parents=True, exist_ok=True)
        for action, skill, target, _reason in planned:
            if action == "unchanged":
                continue
            copy_skill(skill, target)

    if dry_run:
        console_for(sys.stdout).print("Dry run: no files written.")

    console_for(sys.stdout).print(f"Destination: {display_path(dest)}")
    rows = [
        (ACTION_FROM_PLAN[action], skill_name(skill))
        for action, skill, _target, _reason in planned
    ]
    counts = {key: 0 for key in ("added", "overwritten", "unchanged")}
    for action, _skill, _target, _reason in planned:
        counts[ACTION_FROM_PLAN[action]] += 1
    caption = (
        f"{counts['added']} added, "
        f"{counts['overwritten']} overwritten, "
        f"{counts['unchanged']} unchanged"
    )
    print_table(
        ("Action", "Skill"),
        rows,
        action_index=0,
        caption=caption,
        nowrap_headers=("Skill",),
    )

    return 0


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        return sync_skills(
            source=args.source.expanduser().resolve(),
            dest=args.dest.expanduser(),
            force=args.force,
            dry_run=args.dry_run,
        )
    except (FileNotFoundError, ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
