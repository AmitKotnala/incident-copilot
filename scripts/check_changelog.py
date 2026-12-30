"""Changelog guard: fail CI when a module's code changes but its CHANGELOG.md does not.

Usage (CI):  uv run python scripts/check_changelog.py --base origin/main
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULE_GLOBS = ("packages/*", "pipeline/*", "infra/*", "ui")


def discover_module_roots(repo_root: Path = REPO_ROOT) -> list[str]:
    """Every directory matching MODULE_GLOBS that has a CHANGELOG.md, as repo-relative paths."""
    roots: list[str] = []
    for pattern in MODULE_GLOBS:
        for path in sorted(repo_root.glob(pattern)):
            if path.is_dir() and (path / "CHANGELOG.md").exists():
                roots.append(path.relative_to(repo_root).as_posix())
    return roots


def _code_prefixes(root: str) -> tuple[str, ...]:
    """Path prefixes that count as code for a module. The trailing slash is deliberate."""
    if root.startswith("infra/"):
        return (f"{root}/",)
    return (f"{root}/src/", f"{root}/models/", f"{root}/app/")


def changed_modules_missing_changelog(
    changed_files: list[str], module_roots: list[str]
) -> list[str]:
    """Return the sorted module roots whose code changed without their CHANGELOG.md changing.

    A module counts as touched when a changed file lives under:
      - <root>/src/, <root>/models/ or <root>/app/   (packages, pipeline/*, ui)
      - anywhere under <root>/                       (infra/* only)
    Tests-only and docs-only changes do not count.
    """
    changed = set(changed_files)
    return sorted(
        root
        for root in module_roots
        if f"{root}/CHANGELOG.md" not in changed
        and any(path.startswith(_code_prefixes(root)) for path in changed)
    )


def git_changed_files(base: str) -> list[str]:
    """Files changed on this branch since it forked from `base` (three-dot diff)."""
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return [line for line in result.stdout.splitlines() if line]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main", help="git ref to diff against")
    args = parser.parse_args(argv)

    missing = changed_modules_missing_changelog(
        git_changed_files(args.base), discover_module_roots()
    )
    if missing:
        sys.stderr.write(
            "CHANGELOG.md not updated for changed module(s):\n"
            + "".join(f"  - {root}\n" for root in missing)
            + "Add an entry under '## [Unreleased]' in each (see CONTRIBUTING.md).\n"
        )
        return 1
    sys.stdout.write("changelog guard: ok\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
