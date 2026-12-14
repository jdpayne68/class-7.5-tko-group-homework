---
name: rikb-refactor
description: Perform a requested behavior-preserving code refactor using relevant RIKB architecture, constraints, and evidence.
---

# rikb-refactor

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. Otherwise resolve the symlinks in this `SKILL.md` path and walk up to the nearest directory containing `rikb-system-prompt.md` (Golden) or `rikb/framework/rikb-system-prompt.md` (use that framework). Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `prompts/workflow_optimization/knowledge-aware-refactoring-workflow.md` and the applicable focused refactor prompt. Inspect source and relevant indexed architecture, dependencies, risks, and tests before editing. Check write access before an implementation edit. Check the project’s test command, runtime and necessary fixtures before using a test as acceptance evidence. With read-only source, provide the proposed patch or review. With missing test tools, use feasible static checks and name the behavioral test still outstanding. Preserve user changes, use small scoped edits, and validate actual behavior with relevant existing tests. A request to review or plan a refactor is not a request to implement it. When implementation is authorized, reconcile affected RIKB knowledge and derived reports with evidence and snapshots according to the update workflow. Report behavior changes, tests, and limitations; do not deploy or publish.
