---
name: rikb-health
description: Check RIKB health, broken references, portable paths, retrieval policy, or snapshot hygiene without changing files.
---

# rikb-health

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. Otherwise resolve the symlinks in this `SKILL.md` path and walk up to the nearest directory containing `rikb-system-prompt.md` (Golden) or `rikb/framework/rikb-system-prompt.md` (use that framework). Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `rikb-health-workflow.md`. Before invoking the validators, confirm an available Python 3 interpreter, locate each script in the target or Golden, and check the target policy and schema for retrieval validation. If Python is unavailable, inspect the records directly and mark automated checks unrun. Let the health tool report its optional YAML checks. Run all three documented validator commands from `rikb-codex-skills.md` with explicit target arguments. Inspect their output and exit codes separately; health does not orchestrate the other validators. Report errors, warnings, optional-tool skips, and a prioritized repair plan. Review evidence freshness and snapshot lifecycle where relevant; structural checks alone do not verify factual claims. Default is read-only, including validation.yaml and snapshots. Make repairs only when the user has requested them, then use the update reconciliation workflow and rerun affected checks. Do not install dependencies, delete history, or treat warnings as full validation.
