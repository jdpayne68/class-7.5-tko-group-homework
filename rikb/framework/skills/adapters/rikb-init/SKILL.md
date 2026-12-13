---
name: rikb-init
description: Initialize or repair a project RIKB and its Codex skill setup when asked to set up repository intelligence.
---

# rikb-init

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read and execute `rikb-init.md` and its required governing documents. Resolve an explicit target before writing. Preserve partial RIKB artifacts and user-edited host instructions. When using an already installed framework, verify its existing discovery assets and continue bootstrap; do not run the Golden-only installer from the pinned bundle. Missing installation assets require a complete Golden source or an explicitly scoped manual repair. Install discovery assets as described in `rikb-codex-skills.md`; installing skills does not itself initialize the knowledge base. Generate evidence-backed baseline artifacts, index/manifest entries, validation, and a unique initial snapshot. Validate the target with the tool contracts before reporting complete. Writes are limited to RIKB and the documented bootstrap integration files; source implementation requires a separate request.
