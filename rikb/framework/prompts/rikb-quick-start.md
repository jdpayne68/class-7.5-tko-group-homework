# RIKB Quick Start

## Codex-native and casual requests

First install host skills as described in [Codex integration](../rikb-codex-skills.md). Then use `$rikb-init`, `$rikb-update`, `$rikb-health`, or `$rikb-query`, or simply ask:

- “Check this repository's RIKB health.”
- “Refresh the knowledge base after these changes and preserve its history.”
- “Compare crew ordering in the original app and its serverless version.”
- “If we rename this event field, which consumers and stored records are affected?”
- “Trace one finding from the correlation agent to the response agent. Show the handoffs.”
- “Write a runbook for restoring this service using the repository's scripts.”
- “Correct this stale fact in the RIKB.”

The slash examples below are RIKB text conventions when passed to the agent, not native command registrations. A knowledge lookup is read-only; a request to correct knowledge authorizes the relevant update workflow.


Use these prompts to invoke Golden RIKB quickly without rewriting the full framework prompt each time.

Replace `golden_rikb_PATH` with the actual Golden RIKB location supplied by the current environment. Do not write that absolute path into repository-local active metadata.

For the full command model, see:

- [RIKB Skill-First Command Interface](../rikb-skill-interface.md)
- [Golden RIKB Core Skills](../skills/README.md)
- [RIKB Retrieval Policy](../retrieval-policy.yaml)

When repository-local RIKB context is present, select the smallest retrieval tier that satisfies the task before loading artifacts.

## Single Repository Initialization

```text
Load the canonical Golden RIKB framework from:

golden_rikb_PATH

Then run /init against this repository:

REPOSITORY_PATH
```

## Single Repository Refresh

```text
Load the canonical Golden RIKB framework from:

golden_rikb_PATH

Then run /update against this repository:

REPOSITORY_PATH
```

Equivalent alias:

```text
/refresh
```

## Multi-Repository Sequential Initialization

```text
Load the canonical Golden RIKB framework from:

golden_rikb_PATH

Run /init on these repositories one at a time.

Complete and validate each repository-local RIKB before starting the next:

REPOSITORY_PATH_1
REPOSITORY_PATH_2
REPOSITORY_PATH_3
```

## Maximum-Safety Refactor

```text
Load the canonical Golden RIKB framework from:

golden_rikb_PATH

Run /safe/refactor against this repository:

REPOSITORY_PATH

Use task-proportional repository-local RIKB context if present. Produce a plan before implementation and do not make high-risk changes without explicit approval.
```

## Skill Discovery

```text
Load the canonical Golden RIKB framework from:

golden_rikb_PATH

Run /skills and show the currently available Golden RIKB, repository-local RIKB, and agent-exposed skills.
```
