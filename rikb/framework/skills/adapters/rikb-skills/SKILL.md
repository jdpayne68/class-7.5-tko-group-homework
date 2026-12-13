---
name: rikb-skills
description: Discover installed RIKB skills, commands, aliases, and available workflows when asked what RIKB can do.
---

# rikb-skills

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read `skills/core-skills.yaml` and `rikb-skill-interface.md`. Inspect the host `.agents/skills/*/SKILL.md` and the runtime's skill list. Show canonical names, `$rikb-*` invocations, RIKB text aliases, purpose, and whether each is runtime-discovered, present on disk only, or unavailable. Read the registry’s `extension_registry` for domain extensions. Check native discovery separately from framework package availability. List local extensions without changing core identities. A slash alias is interpreted text if delivered to the agent, not automatic native command registration. Do not write files.
