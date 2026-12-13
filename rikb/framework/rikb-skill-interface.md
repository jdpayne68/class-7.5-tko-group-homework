# RIKB Skill-First Command Interface

## Codex and natural-language routing

Use [Codex skills integration](rikb-codex-skills.md) for discovery and installation. Each core registry entry has one `codex_skill` adapter; aliases and modifiers do not get duplicate folders. `$rikb-health` selects the Codex skill explicitly. Natural requests such as “check RIKB health,” “update what we know,” and “explain this dependency” select health, update, and query respectively when those skills are available. Do not require slash syntax or initialize RIKB to answer a question. `$rikb-query` (`/query`, `/rikb-query`) performs targeted read-only retrieval.

Slash examples in this document describe RIKB text interpretation when the runtime delivers them to the agent. They do not register or override native application commands. Respect host command handling. Discovery should distinguish runtime-available skills from files merely present on disk and unavailable backing resources.


For a matching domain task, consult the core registry’s `extension_registry` pointer. Load only that extension’s route. Terraform style discovery and operator runbook authoring each have a native skill and a portable package in the pinned framework. The selected extension’s workflow explains when to use each.

## Purpose

This document defines the canonical skill-first command interface for Golden RIKB.

The `/` interface is a user-facing entry point into the existing RIKB skill architecture. It is not a separate command architecture.

Agents using Golden RIKB must treat slash-prefixed input as explicit RIKB skill intent, resolve it through the canonical skill model, then execute the resolved skill using the relevant RIKB knowledge, protocols, workflows, prompts, and safety rules.

## Core Principle

When user input begins with `/`, prioritize RIKB skill resolution.

Normal natural-language interaction remains valid. The slash interface simply gives users an explicit way to request skill-first behavior.

```text
User Intent
    |
    v
Command
    |
    v
Alias Resolution
    |
    v
Modifier Resolution
    |
    v
Canonical Skill
    |
    v
RIKB Knowledge / Context
    |
    v
Protocols
    |
    v
Workflow
    |
    v
Execution
```

## Golden Versus Repository Skill Boundary

Golden RIKB defines the core command grammar, core skills, modifiers, skill resolution rules, and safety semantics.

Repository-local RIKBs may add repository-specific skills, aliases, workflows, or modifiers, but they must not redefine Golden RIKB core semantics.

```text
Golden RIKB Framework
|
+-- Core protocols
+-- Core skills
+-- Command grammar
+-- Skill resolution
+-- Safety behavior
+-- Canonical conventions
    |
    v
Repository RIKB
|
+-- Repository knowledge
+-- Repository-specific skills
+-- Repository workflows
+-- Repository-specific aliases/extensions
```

## Command Grammar

Use this grammar for RIKB slash invocations:

```text
RIKB Invocation
|
+-- Namespace
+-- Modifier(s)
+-- Skill Or Alias
+-- Argument(s)
```

Supported forms:

```text
/<skill>
/<alias>
/<modifier>-<skill>
/<modifier>/<skill>
/<skill>/<arguments>
/rikb-<skill>
```

Examples:

```text
/init
/rikb-init
/start
/update
/refresh
/safe-refactor
/safe/refactor
/plan/security
```

Do not over-engineer parsing. Agents should support these forms before introducing additional command syntax.

## Namespace

`rikb-` is the canonical namespace for RIKB skills.

The namespace may be omitted when the shortened command is registered or unambiguous.

Examples:

```text
/rikb-init
/init
```

Both may resolve to the canonical skill identity:

```text
rikb-init
```

## Skill Resolution Order

When slash input is present, resolve in this order:

1. Parse the raw invocation.
2. Identify namespace, modifiers, skill or alias, and arguments.
3. Normalize the requested name.
4. Resolve aliases to a canonical skill identity.
5. Resolve modifiers separately from the skill.
6. Locate the canonical skill definition.
7. Load required Golden RIKB knowledge and protocols.
8. Select the smallest retrieval tier from `retrieval-policy.yaml`.
9. Load repository-local RIKB context when applicable.
10. Execute the resolved workflow.
11. Validate output according to RIKB rules.

If the skill cannot be resolved, do not invent a new skill. Use discovery behavior:

- show available skills when appropriate
- suggest likely matches
- ask for clarification when needed
- record unresolved repository-specific intent only when running inside a repository RIKB workflow

## Canonical Skill Identity

Every command and alias resolves to one canonical skill identity.

Do not create duplicate skills for multiple invocation forms.

Example:

```text
/rikb-init
/init
/start
```

All resolve to:

```text
rikb-init
```

## Modifiers

Modifiers alter skill execution behavior. They do not create duplicate skills.

The initial core modifier is:

```text
safe
```

`/safe` requests maximum-safety interpretation of the associated operation.

It strengthens existing RIKB safety behavior by favoring:

- more inspection before action
- more explicit plans
- stronger preservation of existing work
- conservative edit scope
- more validation
- higher verification thresholds based on risk
- stronger provenance, conflict, and lineage preservation
- stronger confirmation before high-impact operations
- clearer rollback or recovery guidance

`/safe` does not imply normal RIKB execution is unsafe. RIKB safety rules remain mandatory by default.

## Modifier Composition

Modifiers compose with skills.

These invocations are equivalent in meaning:

```text
/safe-refactor
/safe/refactor
```

Conceptual resolution:

```text
safe modifier
      +
rikb-refactor skill
      |
      v
maximum-safety refactor execution
```

Do not create separate duplicate skills such as:

```text
safe-refactor
safe-update
safe-init
safe-plan
```

unless the framework later defines a truly separate capability.

## Core Skills

Golden RIKB core skills are registered in:

```text
skills/core-skills.yaml
```

The core interface includes:

```text
/skills
/init
/start
/update
/refresh
/health
/validate
/refactor
/overview
/brainstorm
/plan
/query
/query/trace-flow
/compare
/impact
/safe
/safe-refactor
/safe/refactor
```

## `/skills`

`/skills` is the skill discovery entry point.

It should show the skills currently available to the agent in the current RIKB environment.

At minimum, display:

- user-facing command
- canonical skill name
- aliases
- modifiers
- concise purpose

`/skills` should combine:

- Golden RIKB core skills
- available repository-local RIKB skills, if present
- relevant agent-native skills, if the runtime exposes them

It should not be static documentation only. It should reflect the current environment as accurately as the agent can determine.

## Core Skill Map

| User-Facing Command | Canonical Skill | Aliases | Purpose |
|---|---|---|---|
| `/skills` | `rikb-skills` | `/rikb-skills` | Discover available RIKB skills and aliases. |
| `/init` | `rikb-init` | `/rikb-init`, `/start` | Initialize local `rikb/` and run first repository analysis. |
| `/update` | `rikb-update` | `/rikb-update`, `/refresh`, `/rikb-refresh` | Refresh existing local RIKB incrementally. |
| `/health` | `rikb-health` | `/rikb-health`, `/validate`, `/rikb-validate` | Run read-only RIKB health, hygiene, and validation workflow. |
| `/refactor` | `rikb-refactor` | `/rikb-refactor` | Run knowledge-aware refactoring workflow. |
| `/overview` | `rikb-overview` | `/rikb-overview` | Produce repository intelligence overview from RIKB context. |
| `/brainstorm` | `rikb-brainstorm` | `/rikb-brainstorm` | Explore improvement ideas using RIKB evidence and constraints. |
| `/plan` | `rikb-plan` | `/rikb-plan` | Produce a safe, evidence-backed implementation or remediation plan. |
| `/query` | `rikb-query` | `/rikb-query` | Answer a focused question. Use the `trace-flow` argument to follow one transaction through its actual handoffs. |
| `/compare` | `rikb-compare` | `/rikb-compare` | Compare the same behavior across named targets with evidence from both sides. |
| `/impact` | `rikb-impact` | `/rikb-impact` | Trace the downstream consequences of a proposed change and identify checks. |
| `/safe` | `safe` modifier | `/maximum-safety` | Apply maximum-safety behavior to a compatible skill. |

## Relationship To Golden Prompts

Skills may be backed by one or more Golden prompts or protocols.

Examples:

- `rikb-init` uses `rikb-init.md`, `rikb-bootstrap-scaffold.md`, and RIKB orchestration.
- `rikb-update` uses RIKB refresh mode from `rikb-system-prompt.md`, `rikb-agent-orchestration.md`, and the integrity lifecycle in `rikb-integrity-model.md`.
- `rikb-health` uses `rikb-health-workflow.md`, validation mode from `rikb-agent-orchestration.md`, and the portable health validator when available.
- `rikb-refactor` uses `prompts/workflow_optimization/knowledge-aware-refactoring-workflow.md`.
- `rikb-plan` uses remediation, roadmap, maturity, and workflow planning artifacts.

Prompts remain reusable workflow assets. Skills are the command-facing and agent-routing layer that resolves user intent into those assets.

## Skill-First Agent Behavior

When `/` is present:

1. Prioritize skill resolution over natural-language interpretation.
2. Resolve aliases before choosing behavior.
3. Resolve modifiers separately from skills.
4. Load relevant Golden RIKB protocols.
5. Select the smallest retrieval tier from `retrieval-policy.yaml`.
6. Load repository-local RIKB context when applicable.
7. Execute the resolved workflow.
8. Validate before reporting completion.

Examples:

```text
/refresh
```

resolves to:

```text
rikb-update
```

```text
/safe/refactor
```

resolves to:

```text
modifier: safe
skill: rikb-refactor
execution: maximum-safety refactor
```

## Reconciliation Rules

Prefer:

```text
one canonical capability
        +
clear aliases
        +
composable modifiers
```

over multiple near-duplicate skills.

When reviewing or adding skills:

- preserve existing Golden RIKB capabilities
- expose existing workflows as skills when useful
- treat alternate names as aliases when behavior is the same
- treat behavioral constraints as modifiers when they compose across skills
- avoid duplicate skill files for composed behavior
- document backing prompts, protocols, and artifacts
- keep user-facing command names short and action-oriented

## Missing Or Ambiguous Skills

If no valid skill or alias can be resolved:

1. Do not invent behavior.
2. Show likely matches when available.
3. Offer `/skills`.
4. Ask for clarification if needed.

If multiple skills match:

1. Prefer exact command match.
2. Prefer registered alias match.
3. Prefer canonical `rikb-` namespace match.
4. Ask for clarification when ambiguity remains.

## Framework Authority

This command interface is part of Golden RIKB.

Downstream repository-local RIKBs inherit these conventions and may extend them, but should not redefine:

- slash intent
- `rikb-` namespace behavior
- core skill identities
- alias resolution rules
- modifier composition semantics
- `/safe` meaning
- `/skills` discovery behavior

Repository-specific extensions should be registered locally and cross-reference Golden RIKB rather than replacing it.
