---
name: rikb-health
description: Check RIKB health, broken references, portable paths, retrieval policy, or snapshot hygiene without changing files.
---

# rikb-health

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `rikb-health-workflow.md`. Run all three documented validator commands from `rikb-codex-skills.md` with explicit target arguments. Inspect their output and exit codes separately; health does not orchestrate the other validators. Report errors, warnings, optional-tool skips, and a prioritized repair plan. Review evidence freshness and snapshot lifecycle where relevant; structural checks alone do not verify factual claims. Default is read-only, including validation.yaml and snapshots. Make repairs only when the user has requested them, then use the update reconciliation workflow and rerun affected checks. Do not install dependencies, delete history, or treat warnings as full validation.
