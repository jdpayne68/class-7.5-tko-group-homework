---
name: rikb-update
description: Refresh, revise, or extend existing RIKB knowledge after repository changes or new evidence; preserve history and snapshots.
---

# rikb-update

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read refresh mode in `rikb-system-prompt.md`, `rikb-agent-orchestration.md`, and reconciliation/snapshot rules in `rikb-integrity-model.md` and `rikb-artifact-contracts.md`. Inspect the local manifest, index, changed source, and affected evidence. Reconcile claims against current source, preserve stable IDs and provenance, and distinguish stale facts from conflicting evidence. Update owning structured artifacts first, then dependent reports, index, manifest, validation, and history. Use a new snapshot path for meaningful changes; never overwrite an earlier execution or churn semantic no-ops. An update authorizes relevant knowledge edits, not source refactoring or deleting history. Use installed tools and report exact checks and remaining uncertainty.
