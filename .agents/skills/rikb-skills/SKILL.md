---
name: rikb-skills
description: Discover installed RIKB skills, commands, aliases, and available workflows when asked what RIKB can do.
---

# rikb-skills

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. Otherwise resolve the symlinks in this `SKILL.md` path and walk up to the nearest directory containing `rikb-system-prompt.md` (Golden) or `rikb/framework/rikb-system-prompt.md` (use that framework). Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `skills/core-skills.yaml` and `rikb-skill-interface.md`. Compare the target’s `.agents/skills/` and the personal skill directory with the runtime’s skill list. Identify which scope supplied each match. Show canonical names, `$rikb-*` invocations, RIKB text aliases, purpose, and whether each is runtime-discovered, present on disk only, or unavailable. Read the registry’s `extension_registry` for domain extensions. Check native discovery separately from framework package availability. If the session cannot expose its runtime list, report the registry and disk inventory with discovery marked unverified. List local extensions without changing core identities. A slash alias is interpreted text if delivered to the agent, not automatic native command registration. Do not write files.
