#!/usr/bin/env python3
"""Portable health checks for a repository-local RIKB.

Run from a repository root after bootstrapping local RIKB:

    python3 rikb/tools/rikb_health_check.py

or from Golden against a target repo:

    python3 golden_rikb_PATH/tools/rikb_health_check.py /path/to/repo

The check is read-only. It prefers yq/yamllint when available and falls back
without failing solely because optional tools are missing.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import shutil
import subprocess
import sys


DEFAULT_RIKB_DIR_NAMES = ("rikb",)
ARTIFACT_PATH_RE = re.compile(r"^\s*-\s+path:\s+(?P<path>.+?)\s*$", re.MULTILINE)


@dataclass
class HealthResult:
    errors: list[str]
    warnings: list[str]

    def add_error(self, message: str) -> None:
        self.errors.append(message)

    def add_warning(self, message: str) -> None:
        self.warnings.append(message)


def find_repo_root(value: str | None) -> Path:
    if value:
        return Path(value).expanduser().resolve()
    cwd = Path.cwd().resolve()
    for current in (cwd, *cwd.parents):
        if (current / ".git").exists() or any((current / name).exists() for name in DEFAULT_RIKB_DIR_NAMES):
            return current
    return cwd


def find_rikb_dir(repo_root: Path) -> Path:
    if (repo_root / "index.yaml").exists() or (repo_root / "manifest.yaml").exists():
        return repo_root
    for name in DEFAULT_RIKB_DIR_NAMES:
        candidate = repo_root / name
        if candidate.exists():
            return candidate
    raise SystemExit(f"No RIKB directory found under {repo_root}")


def run_tool(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, capture_output=True, text=True, check=False)


def check_yaml_tools(rikb_dir: Path, result: HealthResult) -> None:
    yaml_files = sorted([*rikb_dir.rglob("*.yaml"), *rikb_dir.rglob("*.yml")])
    yaml_files = [path for path in yaml_files if rikb_dir / "vault" not in path.parents]
    yq = shutil.which("yq")
    yamllint = shutil.which("yamllint")

    if yq:
        for path in yaml_files:
            completed = run_tool([yq, ".", str(path)])
            if completed.returncode != 0:
                result.add_error(f"YAML parse failed: {path.relative_to(rikb_dir)}: {completed.stderr.strip()}")
    else:
        result.add_warning("yq unavailable; skipped yq YAML parse validation")

    if yamllint and yaml_files:
        completed = run_tool([yamllint, *map(str, yaml_files)])
        if completed.returncode != 0:
            # yamllint reports style warnings as nonzero. Keep them visible but
            # avoid treating formatting noise as semantic RIKB failure.
            lines = completed.stdout.strip().splitlines()
            preview = "\n".join(lines[:80])
            if len(lines) > 80:
                preview += f"\n... truncated {len(lines) - 80} additional yamllint line(s)"
            result.add_warning("yamllint reported issues:\n" + preview)
    else:
        result.add_warning("yamllint unavailable; skipped YAML style validation")


def artifact_paths(path: Path) -> list[str]:
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8", errors="replace")
    return [match.group("path").strip().strip("'\"") for match in ARTIFACT_PATH_RE.finditer(text)]


def resolves(path_text: str, repo_root: Path, rikb_dir: Path) -> bool:
    path = Path(path_text)
    if path.is_absolute():
        return path.exists()
    if path_text.startswith("../"):
        return (rikb_dir / path).resolve().exists()
    return (rikb_dir / path).exists() or (repo_root / path).exists()


def check_required_files(rikb_dir: Path, result: HealthResult) -> None:
    for name in ("manifest.yaml", "index.yaml", "retrieval-policy.yaml", "path-policy.yaml"):
        if not (rikb_dir / name).exists():
            result.add_error(f"missing required RIKB file: {name}")


def check_artifact_paths(repo_root: Path, rikb_dir: Path, result: HealthResult) -> None:
    for source_name in ("index.yaml", "manifest.yaml"):
        source = rikb_dir / source_name
        for path_text in artifact_paths(source):
            if not resolves(path_text, repo_root, rikb_dir):
                result.add_error(f"{source_name}: artifact path does not resolve: {path_text}")


def check_retrieval_hygiene(rikb_dir: Path, result: HealthResult) -> None:
    index = rikb_dir / "index.yaml"
    if not index.exists():
        return
    text = index.read_text(encoding="utf-8", errors="replace")
    high_cost_history = []
    for block in text.split("\n  - path:"):
        if "estimated_retrieval_cost: high" in block and "default_retrieval: false" not in block:
            first = block.splitlines()[0].strip()
            high_cost_history.append(first)
    if high_cost_history:
        result.add_warning("high-cost indexed artifacts are not explicitly excluded from default retrieval: " + ", ".join(high_cost_history[:10]))


def check_orphaned_rikb_files(rikb_dir: Path, result: HealthResult) -> None:
    indexed = set(artifact_paths(rikb_dir / "index.yaml")) | set(artifact_paths(rikb_dir / "manifest.yaml"))
    if not indexed:
        return
    actual = {
        path.relative_to(rikb_dir).as_posix()
        for path in rikb_dir.rglob("*")
        if rikb_dir / "vault" not in path.parents and path.is_file() and path.name != ".DS_Store" and path.suffix.lower() in {".yaml", ".yml", ".json", ".md"}
    }
    normalized_indexed = {item.removeprefix("../") for item in indexed if not Path(item).is_absolute()}
    orphaned = sorted(item for item in actual if item not in normalized_indexed)
    if orphaned:
        result.add_warning(f"{len(orphaned)} RIKB files are not referenced by index.yaml or manifest.yaml")


def validate(repo_root: Path) -> int:
    rikb_dir = find_rikb_dir(repo_root)
    result = HealthResult(errors=[], warnings=[])

    check_required_files(rikb_dir, result)
    check_yaml_tools(rikb_dir, result)
    check_artifact_paths(repo_root, rikb_dir, result)
    check_retrieval_hygiene(rikb_dir, result)
    check_orphaned_rikb_files(rikb_dir, result)

    print(f"RIKB health check: {rikb_dir}")
    for warning in result.warnings:
        print(f"WARNING: {warning}")
    for error in result.errors:
        print(f"ERROR: {error}", file=sys.stderr)

    if result.errors:
        print(f"RIKB health check failed with {len(result.errors)} error(s)", file=sys.stderr)
        return 1

    print("RIKB health check passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo_root", nargs="?", help="Target repository root. Defaults to current repository.")
    args = parser.parse_args()
    return validate(find_repo_root(args.repo_root))


if __name__ == "__main__":
    raise SystemExit(main())
