---
name: rikb-brainstorm
description: Explore repository improvement ideas grounded in RIKB evidence and constraints when asked to brainstorm possibilities.
---

# rikb-brainstorm

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. Otherwise resolve the symlinks in this `SKILL.md` path and walk up to the nearest directory containing `rikb-system-prompt.md` (Golden) or `rikb/framework/rikb-system-prompt.md` (use that framework). Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `prompts/workflow_optimization/repository-evolution-planning-workflow.md` and targeted local opportunities, roadmap, and maturity artifacts. Separate observed needs from speculative options, compare benefit, effort, risk, and evidence, and prefer incremental maintainable ideas. This is exploration: do not implement ideas or persist speculative claims as verified facts. When asked to save ideas, locate the owning structured artifact and check write access. Record confidence and provenance there. If it is unavailable, deliver the ideas in chat and identify the intended destination.
