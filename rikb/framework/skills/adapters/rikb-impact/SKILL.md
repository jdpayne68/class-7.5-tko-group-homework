---
name: rikb-impact
description: Assess what a proposed repository change or diff could affect. Trace direct and downstream consumers of the changed contract, cite dependency evidence, and identify focused verification checks.
---

# rikb-impact

Identify the target project, baseline, and proposed change. State the contract that changes in terms a consumer could observe, such as a removed event field, a new default, or a renamed command. When supplied a diff, inspect the changed behavior and its old contract as well as the added lines.

## Locate context

Resolve the target project from the request, the active workspace, and its project instructions. In a monorepo use the named project. Read each target's own `rikb/index.yaml` and `rikb/retrieval-policy.yaml` when available. If absent, use scoped source inspection and say so. A personal skill directory or Golden's methodology folder does not select the target.

For framework guidance prefer the target's `rikb/framework/`. Otherwise resolve the adapter file's symlinks and walk upwards to the nearest `rikb-system-prompt.md` (Golden source), or ancestor containing `rikb/framework/rikb-system-prompt.md` (installed host). Read `rikb-codex-skills.md` there for integration details when needed. If neither exists, report the missing framework and continue from available project evidence.

## Follow consumers

1. Start at the owner or writer of the affected contract. Follow actual readers, callers, bindings, subscriptions, configuration, and documentation as the change warrants.
2. Trace each significant edge to evidence of how the consumer uses the contract. Include direct and transitive effects. A dispatcher may pass a payload through unchanged while a later reader depends on its shape. Capture transformations, version gates, fallback behavior, and persisted older records when they affect the outcome.
3. Stop a branch where the value or behavior ceases to propagate, the path leaves the agreed scope, or the next consumer is unknown. Identify that boundary. Treat a matching name, permission grant, or missing search result as a lead. Check source or qualify the inference before attributing impact.
4. Present the affected path, direct or downstream consumer, anticipated consequence under the named conditions, and supporting repository-relative source. Distinguish confirmed dependencies from inferred effects and unverified external consumers. Include focused checks that could confirm compatibility or expose a regression. Label checks actually run separately from proposed checks.

Return the assessment in chat. This read-only workflow can supply evidence to `rikb-plan` if the user wants the work sequenced. Implementation, deployment, and persistent RIKB updates require their own requested scope.
