---
name: rikb-refactor
description: Perform a requested behavior-preserving code refactor using relevant RIKB architecture, constraints, and evidence.
---

# rikb-refactor

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `prompts/workflow_optimization/knowledge-aware-refactoring-workflow.md` and the applicable focused refactor prompt. Inspect source and relevant indexed architecture, dependencies, risks, and tests before editing. Preserve user changes, use small scoped edits, and validate actual behavior with relevant existing tests. A request to review or plan a refactor is not a request to implement it. When implementation is authorized, reconcile affected RIKB knowledge and derived reports with evidence and snapshots according to the update workflow. Report behavior changes, tests, and limitations; do not deploy or publish.
