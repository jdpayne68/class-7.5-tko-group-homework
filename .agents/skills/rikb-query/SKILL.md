---
name: rikb-query
description: Look up a repository fact, design decision, component, or dependency, or trace how a specific request, event, or record moves through the system.
---

# rikb-query

## Locate context

Resolve the target project from the request, the active workspace, and its project instructions. In a monorepo use the named project. Read each target's own `rikb/index.yaml` and `rikb/retrieval-policy.yaml` when available. If absent, use scoped source inspection and say so. A personal skill directory or Golden's methodology folder does not select the target.

For framework guidance prefer the target's `rikb/framework/`. Otherwise resolve the adapter file's symlinks and walk upwards to the nearest `rikb-system-prompt.md` (Golden source), or ancestor containing `rikb/framework/rikb-system-prompt.md` (installed host). Read `rikb-codex-skills.md` there for integration details when needed. If neither exists, report the missing framework and continue from available project evidence.

## Workflow

Start at local `rikb/index.yaml`; select the smallest relevant set of current artifacts using `rikb/retrieval-policy.yaml`. Inspect referenced source before relying on consequential or stale claims. Answer the specific question with repository-relative evidence links and distinguish observations, inference, conflicts, and unknowns. Expand retrieval only when the first evidence is insufficient. If no RIKB exists, answer from scoped source inspection and say so. Do not initialize, rewrite knowledge, or create snapshots for a read-only question. If asked to remember or correct a fact, switch to the update workflow within the authorized scope.

## Trace a flow

Use the optional `trace-flow` mode for “how does this get from A to B?” or an explicit request such as `/query/trace-flow finding publication to incident creation`. In Codex use `$rikb-query trace-flow …`. Select the entry point, event or record, and requested destination. Follow the producer and routing configuration through each receiver. Include queue or store boundaries, triggers, and conditions that choose a branch. Distinguish a direct call from a scheduled read or asynchronous delivery. A role permission alone does not establish a route.

Return a short ordered trace, or a table for branching paths. For each handoff show **source → action and data → destination**, with source references. Distinguish what is configured from what a dated runtime observation confirms. If the trail ends at publication, show the last supported step and what evidence would establish receipt or processing. Use the ordinary concise answer for a single-fact question.
