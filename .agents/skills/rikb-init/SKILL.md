---
name: rikb-init
description: Initialize or repair a project RIKB and its Codex skill setup when asked to set up repository intelligence.
---

# rikb-init

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. Prefer the target’s `REPO/rikb/framework/` as `FRAMEWORK` when it contains `rikb-system-prompt.md`. For a fresh project, prefer the bundled `assets/golden_rikb/` beside this SKILL.md when it contains the `rikb` launcher. Use that directory as Golden for the installer and governing documents. For a personal skill symlink, resolve the skill directory. If its final three components are exactly `skills/adapters/rikb-init`, walk up three directories. Use that root as Golden only after verifying `rikb`, `rikb-system-prompt.md`, and `tools/rikb_install_codex_skills.py` exist. If neither layout is available, identify the missing complete distribution. Keep `REPO` pointed at the requested project. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read and execute `rikb-init.md` and its required governing documents. Resolve an explicit target before writing. For a fresh installation, check for Python 3, the complete Golden installer, and write access to the target. For an existing installation, check its pinned files first. If a required write or installer is unavailable, provide an inventory and the next setup step. Before verifying tracking or validators, check Git or Python respectively and identify any unverified result. Preserve partial RIKB artifacts and user-edited host instructions. When using an already installed framework, verify its existing discovery assets and continue bootstrap; do not run the Golden-only installer from the pinned bundle. Missing installation assets require a complete Golden source or an explicitly scoped manual repair. Install discovery assets as described in `rikb-codex-skills.md`; installing skills does not itself initialize the knowledge base. Generate evidence-backed baseline artifacts, index/manifest entries, validation, and a unique initial snapshot. Verify that the project knowledge, snapshots and pinned framework can be tracked with ordinary Git staging. Use the Git checks in `rikb-init.md` to detect lingering ignore rules. Validate the target with the tool contracts before reporting complete. Writes are limited to RIKB and the documented bootstrap integration files; source implementation requires a separate request.
