---
name: rikb-plan
description: Plan repository implementation, remediation, or evolution using RIKB evidence when asked for a roadmap or action plan.
---

# rikb-plan

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. Otherwise resolve the symlinks in this `SKILL.md` path and walk up to the nearest directory containing `rikb-system-prompt.md` (Golden) or `rikb/framework/rikb-system-prompt.md` (use that framework). Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read relevant planning guidance in `prompts/workflow_optimization/repository-readiness-workflow.md` or `technical-debt-prioritization-workflow.md` in the same directory. Retrieve targeted local findings, risks, debt, backlog, and next actions. Produce phased steps with affected paths, dependencies, success criteria, validation, and unresolved assumptions. Planning does not authorize implementing code changes. Persist a plan only when requested, following artifact contracts and updating affected metadata/history.

If asked to save the plan, check the requested destination is writable. Deliver the plan in chat and identify the intended path if the write is unavailable.
