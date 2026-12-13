---
name: rikb-overview
description: Summarize a repository purpose, architecture, risks, strengths, and next actions from its RIKB when asked for an overview.
---

# rikb-overview

## Locate context

Resolve the target project from the user's request or current project instructions; do not assume the enclosing Git root is the intended project in a monorepo. Let `REPO` be that project root. From this skill directory, `../../..` is the skill host root. Use its `rikb/framework/` as `FRAMEWORK` when installed, or the host root itself when it contains `rikb-system-prompt.md` (Golden authoring). Never use the Golden template as the target knowledge base by accident. Paths below are relative to `FRAMEWORK` unless prefixed with `rikb/`, which is relative to `REPO`.

Read `rikb-codex-skills.md` for installation, source ownership, and tool contracts. Use the local `rikb/index.yaml` and `rikb/retrieval-policy.yaml` for targeted retrieval when present. Follow project instructions and the user's scope. Missing framework or tools: report the exact missing path, use available source evidence, and mark checks skipped; do not fabricate successful execution or silently initialize a repository.

## Workflow

Read local `rikb/manifest.yaml`, `rikb/index.yaml`, and selected current reports and owning structured artifacts. Verify high-impact or stale claims against source. Explain purpose, architecture, risks, strengths, next actions, evidence links, and freshness limits concisely. If no RIKB exists, provide a scoped source-based overview and identify that limitation. Do not bootstrap, refresh, or write reports unless requested.
