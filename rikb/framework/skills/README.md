# Golden RIKB Core Skills

## Choose a skill

| I want to… | Open this guide |
| --- | --- |
| Establish a project baseline | [rikb-init](adapters/rikb-init/README.md) |
| Brief a teammate on the project | [rikb-overview](adapters/rikb-overview/README.md) |
| Answer a focused repository question | [rikb-query](adapters/rikb-query/README.md) |
| Check behavior across two implementations or revisions | [rikb-compare](adapters/rikb-compare/README.md) |
| Trace downstream effects of a proposed change | [rikb-impact](adapters/rikb-impact/README.md) |
| Compare possible improvements | [rikb-brainstorm](adapters/rikb-brainstorm/README.md) |
| Sequence a change and define acceptance checks | [rikb-plan](adapters/rikb-plan/README.md) |
| Refactor code while preserving caller behavior | [rikb-refactor](adapters/rikb-refactor/README.md) |
| Record verified changes in the knowledge base | [rikb-update](adapters/rikb-update/README.md) |
| Check the knowledge base and its references | [rikb-health](adapters/rikb-health/README.md) |
| Find the commands available in a checkout | [rikb-skills](adapters/rikb-skills/README.md) |
| Document Terraform conventions from code | [terraform-style-discovery](extensions/terraform-style-discovery/README.md) |
| Write an operator procedure backed by project evidence | [repository-make-runbook](extensions/repository-make-runbook/README.md) |

## Codex adapters

Each skill has one editable definition in [adapters](adapters). The registry pairs its `source_skill` path (such as `skills/adapters/rikb-health/SKILL.md`) with its `codex_skill` path relative to the host (such as `.agents/skills/rikb-health/SKILL.md`). Read [integration guidance](../rikb-codex-skills.md) for host installation, portable backing resources, natural-language routing, and exact validator arguments. `/query` / `$rikb-query` handles focused read-only questions; updates and snapshots remain owned by `rikb-update`.


This directory defines Golden RIKB's canonical skill registry.

The skill registry is the machine-readable source for slash command resolution, aliases, modifiers, backing prompts, protocols, retrieval-tier selection, and workflow routing.

## Files

- [Core Skills Registry](core-skills.yaml): canonical Golden RIKB skills, aliases, modifiers, and backing artifacts.

## Usage

Agents should load this directory when:

- user input begins with `/`
- `/skills` is requested
- a command or alias must be resolved
- a modifier such as `/safe` is present
- a Golden prompt needs to be mapped to a command-facing skill
- repository-local RIKB context needs to be loaded through `retrieval-policy.yaml`

## Command Model

Commands are user-facing.

Canonical skill identities are internal and stable.

Aliases are alternate invocations that resolve to one canonical skill.

Modifiers alter execution behavior without creating duplicate skills.

Use:

```text
command or alias -> canonical skill -> backing protocol/prompt/workflow
```

Do not create multiple skills for identical behavior.

## Register a skill extension

Use the [extension registry](extensions.yaml) for domain capabilities that use RIKB without changing its core commands. The [operator runbook workflow](extensions/repository-make-runbook/references/rikb-workflow.md) shows how to use RIKB with an existing standalone skill. Terraform is the first example. Its workflow owns the [scope, evidence, proposal, and approval rules](extensions/terraform-style-discovery/references/rikb-workflow.md).

1. Find the maintained package and owner. Inspect its frontmatter, resources and dependencies. Reuse the source and installation boundary. For a Golden-owned package, keep its entry point and readable supporting files under `skills/extensions/<name>/`. The current installer carries Markdown, YAML and Python files from this directory into the framework bundle.
2. Add one stable key to `extensions.yaml`. Record the owner, package entry point, native invocation, workflow, inputs, outputs, and dependencies. Use framework-relative paths for bundled instructions and project RIKB-relative paths for project outputs. Declare necessary external anchors in the consuming project's path policy.
3. Describe the tasks that load the skill and those that use approved guidance without it. Define where evidence and proposals go, who approves a revision, and how routine lookup and archival work. Put project artifacts in the owning RIKB using its existing index and history contracts.
4. Test a fresh or relocated fixture with the existing installer suite. Check the first-run route, approval boundary, discovery, and an unrelated request. Check native listing separately if the package is exposed to Codex. Rerun registration against the same key and verify the result is unchanged.
