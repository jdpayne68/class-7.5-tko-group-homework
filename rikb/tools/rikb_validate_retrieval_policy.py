#!/usr/bin/env python3
"""Validate Golden RIKB retrieval policy structure without external packages."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_KEYS = [
    "schema:",
    "default_tier:",
    "canonical_entry_points:",
    "task_classification:",
    "tiers:",
    "selection_defaults:",
    "escalation_signals:",
    "stop_rules:",
    "full_scan_requirements:",
]

REQUIRED_TIERS = [
    "tier_0_minimal_or_skip",
    "tier_1_targeted",
    "tier_2_expanded",
    "tier_3_full_scan",
]


def fail(message: str) -> int:
    print(f"retrieval policy validation failed: {message}", file=sys.stderr)
    return 1


def validate(root: Path) -> int:
    policy = root / "retrieval-policy.yaml"
    schema = root / "schemas" / "retrieval-policy.schema.yaml"

    if not policy.exists():
        return fail("retrieval-policy.yaml is missing")
    if not schema.exists():
        return fail("schemas/retrieval-policy.schema.yaml is missing")

    text = policy.read_text(encoding="utf-8")
    schema_text = schema.read_text(encoding="utf-8")

    for key in REQUIRED_KEYS:
        if key not in text:
            return fail(f"{key.rstrip(':')} missing from retrieval-policy.yaml")

    for tier in REQUIRED_TIERS:
        if tier not in text:
            return fail(f"{tier} missing from retrieval-policy.yaml")
        if tier not in schema_text:
            return fail(f"{tier} missing from retrieval-policy.schema.yaml")

    if not re.search(r"default_tier:\s*tier_1_targeted", text):
        return fail("default_tier must be tier_1_targeted")

    if not re.search(r"path_policy:\n\s+path:\s*path-policy.yaml\n\s+loading:\s*conditional", text):
        return fail("path-policy loading must be conditional")

    if not re.search(r"requires_justification:\s*true", text):
        return fail("full scans must require justification")

    return 0


if __name__ == "__main__":
    root_arg = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    raise SystemExit(validate(root_arg.resolve()))
