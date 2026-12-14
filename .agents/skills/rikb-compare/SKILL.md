---
name: rikb-compare
description: Compare two repository implementations, revisions, or snapshots against expected behavior and report parity, intentional differences, discrepancies, and unknowns with evidence from each side.
---

# rikb-compare

Identify the baseline and candidate by project, path, and revision where available. Use the user's stated expectations to choose observable behaviors or contracts. Ask a focused question only if the baseline or parity expectation is ambiguous enough to change the conclusion. For a neutral comparison, describe differences without assuming either side is defective.

## Locate context

Resolve the target project from the request, the active workspace, and its project instructions. In a monorepo use the named project. Read each target's own `rikb/index.yaml` and `rikb/retrieval-policy.yaml` when available. If absent, use scoped source inspection and say so. A personal skill directory or Golden's methodology folder does not select the target.

For framework guidance prefer the target's `rikb/framework/`. Otherwise resolve the adapter file's symlinks and walk upwards to the nearest `rikb-system-prompt.md` (Golden source), or ancestor containing `rikb/framework/rikb-system-prompt.md` (installed host). Read `rikb-codex-skills.md` there for integration details when needed. If neither exists, report the missing framework and continue from available project evidence.

## Compare the evidence

1. Use the appropriate source for each side. For Git revisions, inspect files at each ref without switching the user's checkout. Check that each requested ref resolves and that its files are readable. If one is unavailable, use a supplied snapshot or ask for the missing revision and mark dependent criteria unverified. A snapshot can substantiate what was recorded at that point. Identify missing source or runtime evidence.
2. Trace equivalent entry points on both sides under comparable inputs, configuration, and defaults. Align by responsibility when files or services were renamed or replaced. Distinguish a difference in implementation from a difference an operator, caller, or user would observe.
3. Present a compact matrix with one row per criterion, a source reference for each side, and a verdict. Use **match** for equivalent behavior within the stated scope, **intentional difference** when an explicit requirement or decision accounts for it, **discrepancy** for an evidenced difference from the baseline, and **unverified** when evidence cannot settle the question. Give the observed difference and mark intent unknown if intent has no source.
4. State what source inspection establishes, what tests or observations actually demonstrated, and the smallest check for each consequential uncertainty. For example, matching authentication configuration can establish the configured enrollment policy. A successful enrollment in both applications requires evidence from both flows.

Return the comparison in chat by default. This is a read-only analysis of both targets. A comparison request alone does not authorize a checkout change, deployment, knowledge refresh, or parity fix.
