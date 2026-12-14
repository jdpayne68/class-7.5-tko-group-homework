#!/usr/bin/env python3
"""Validate portable path usage in a repository-local RIKB.

Run from a repository root after bootstrapping local RIKB:

    python3 rikb/tools/rikb_validate_paths.py

or from Golden against a target repo:

    python3 golden_rikb_PATH/tools/rikb_validate_paths.py /path/to/repo
"""

from __future__ import annotations

import argparse
import fnmatch
from pathlib import Path
import sys


DEFAULT_RIKB_DIR_NAMES = ("rikb",)
DEFAULT_PREFIXES = ("/Users/", "/home/")
DEFAULT_ALLOWED_CONTEXT = ("historical", "provenance", "old", "command log", "generated runtime")


def find_repo_root(value: str | None) -> Path:
    if value:
        return Path(value).expanduser().resolve()
    cwd = Path.cwd().resolve()
    for current in (cwd, *cwd.parents):
        if (current / ".git").exists() or any((current / name).exists() for name in DEFAULT_RIKB_DIR_NAMES):
            return current
    return cwd


def find_rikb_dir(repo_root: Path) -> Path:
    for name in DEFAULT_RIKB_DIR_NAMES:
        candidate = repo_root / name
        if candidate.exists():
            return candidate
    raise SystemExit(f"No RIKB directory found under {repo_root}")


def load_policy(rikb_dir: Path) -> tuple[list[str], list[str], list[str]]:
    policy = rikb_dir / "path-policy.yaml"
    globs = ["*.yaml", "*.json", "*.md", "**/*.yaml", "**/*.json", "**/*.md"]
    prefixes = list(DEFAULT_PREFIXES)
    allowed = list(DEFAULT_ALLOWED_CONTEXT)
    if not policy.exists():
        return globs, prefixes, allowed

    text = policy.read_text(encoding="utf-8")
    # Minimal dependency-free extraction: enough for the template validator while
    # allowing richer YAML parsers in repository-specific tooling.
    if "active_path_globs:" in text:
        extracted: list[str] = []
        in_block = False
        for line in text.splitlines():
            stripped = line.strip()
            if stripped == "active_path_globs:":
                in_block = True
                continue
            if in_block and stripped.startswith("-"):
                extracted.append(stripped[1:].strip().strip('"\''))
            elif in_block and stripped and not line.startswith(" "):
                break
        if extracted:
            globs = [item.removeprefix("rikb/").removeprefix("rikb/") for item in extracted]
    return globs, prefixes, allowed


def context_allows_absolute(text: str, index: int, allowed_terms: list[str]) -> bool:
    window = text[max(0, index - 160): index + 160].lower()
    return any(term.lower() in window for term in allowed_terms)


def iter_target_files(rikb_dir: Path, globs: list[str]) -> list[Path]:
    files: list[Path] = []
    for path in rikb_dir.rglob("*"):
        if (rikb_dir / "vault") in path.parents or not path.is_file() or path.name == ".DS_Store":
            continue
        rel = path.relative_to(rikb_dir).as_posix()
        if any(fnmatch.fnmatch(rel, pattern) for pattern in globs):
            files.append(path)
    return sorted(set(files))


def validate(repo_root: Path) -> int:
    rikb_dir = find_rikb_dir(repo_root)
    globs, prefixes, allowed = load_policy(rikb_dir)
    offenders: list[str] = []

    for path in iter_target_files(rikb_dir, globs):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(repo_root).as_posix()
        if "root_path: /" in text:
            offenders.append(f"{rel}: active root_path stores an absolute path")
        for prefix in prefixes:
            start = 0
            while True:
                idx = text.find(prefix, start)
                if idx == -1:
                    break
                if not context_allows_absolute(text, idx, allowed):
                    offenders.append(f"{rel}: contains unanchored local absolute path prefix {prefix}")
                start = idx + len(prefix)

    manifest = rikb_dir / "manifest.yaml"
    if manifest.exists():
        manifest_text = manifest.read_text(encoding="utf-8", errors="replace")
        if "repo_root_anchor: ${runtime:repo_root}" not in manifest_text:
            offenders.append(f"{manifest.relative_to(repo_root).as_posix()}: missing repo_root_anchor: ${{runtime:repo_root}}")
        if "root_path:" in manifest_text:
            offenders.append(f"{manifest.relative_to(repo_root).as_posix()}: contains retired root_path field")

    if offenders:
        print("RIKB path portability validation failed:")
        for offender in offenders:
            print(f"- {offender}")
        return 1

    print(f"RIKB path portability validation passed: {rikb_dir}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo_root", nargs="?", help="Target repository root. Defaults to current repository.")
    args = parser.parse_args()
    return validate(find_repo_root(args.repo_root))


if __name__ == "__main__":
    raise SystemExit(main())
