# Repository Intelligence Knowledge Base (RIKB) Prompt Set

## Install the standalone Codex skill

Copy the packaged `rikb-init` folder, including its assets, into `~/.codex/skills/`. Open the target project in a fresh Codex session and enter `$rikb-init`. The package includes the Golden framework and installer. Existing projects use their pinned framework. Install Python 3.9 or later and Git for installation and tracking checks.

### Upgrade a shared project

Install the latest shared `rikb-init` package in `~/.codex/skills/`. From the root of an already initialized project, preview the framework and skill changes, then apply them.

```sh
python3 ~/.codex/skills/rikb-init/assets/golden_rikb/rikb "$PWD" --upgrade --dry-run
python3 ~/.codex/skills/rikb-init/assets/golden_rikb/rikb "$PWD" --upgrade
```

If you maintain the Golden source checkout, you can run its installer directly. From the project root, with `GOLDEN` set to the Golden source directory, run:

```sh
python3 "$GOLDEN/rikb" "$PWD" --upgrade --dry-run
python3 "$GOLDEN/rikb" "$PWD" --upgrade
```

One teammate can review and commit the upgrade. Once it is merged, everyone else gets the updated project framework on their next pull. To refresh findings and reports after project changes, run `$rikb-update` in Codex.

### Build a shareable copy

From this Golden source directory, build the skill in a new folder outside the checkout. The destination parent must already exist.

```sh
python3 packaging/build-rikb-init.py ~/Downloads/rikb-init
```

Share the resulting folder. Rebuild it when you want to distribute changes to the framework or adapters.

## Codex integration

See [Codex skills integration](rikb-codex-skills.md) for portable installation and tool contracts. Edit the [adapter sources](skills/adapters). The [skill registry](skills/core-skills.yaml) records each hyphenated source path, its installed Codex path, and its aliases. Install them at the consuming project's `.agents/skills/`, not only under `rikb/`. `$rikb-health`, `$rikb-update`, and `$rikb-query` are explicit Codex invocations; natural requests work through skill descriptions. RIKB slash examples below are agent-interpreted text conventions, not native slash command registration.


`golden_rikb` is the canonical reusable Repository Intelligence Knowledge Base specification.

The goal is no longer to generate isolated repository analysis reports. The goal is to construct, enrich, validate, and maintain each target repository's local `rikb/` directory as that repository's persistent digital twin.

The [skill extension registry](skills/extensions.yaml) routes Terraform style work and requests for operator runbooks to their respective packages. See [how to register an extension](skills/README.md#register-a-skill-extension).

## Naming Model

Use this distinction consistently:

- `golden_rikb`: the reusable canonical specification, ontology, prompt modules, artifact contracts, and orchestration guidance.
- `rikb/`: the version-controlled project knowledge base. Commit its artifacts, snapshots and pinned framework alongside the source so they are available on a fresh clone.

Do not create `golden_rikb` inside target repositories. Do not treat a local `rikb/` directory as the source specification for other repositories.

## Canonical Files

Use these files as the active prompt system:

1. [RIKB System Prompt](rikb-system-prompt.md)
2. [RIKB Ontology](rikb-ontology.md)
3. [RIKB Directory Layout](rikb-layout.md)
4. [RIKB Artifact Contracts](rikb-artifact-contracts.md)
5. [RIKB Agent Orchestration](rikb-agent-orchestration.md)
6. [RIKB Bootstrap Scaffold](rikb-bootstrap-scaffold.md)
7. [RIKB Epistemic Integrity Model](rikb-integrity-model.md)
8. [RIKB Health Workflow](rikb-health-workflow.md)
9. [RIKB Skill-First Command Interface](rikb-skill-interface.md)
10. [RIKB Retrieval Policy](retrieval-policy.yaml)
11. [RIKB Path Policy](path-policy.yaml)
12. [Golden RIKB Core Skills](skills/README.md)
13. [RIKB Prompt Library](prompts/README.md)

## Compatibility Files

These files are retained only as entry points for older references:

- [Repository Analysis Framework](repo-analysis-framework.md)
- [Repository Systems Analysis System Prompt](repository-systems-analysis-system-prompt.md)

They now redirect to the RIKB prompt set.

## Recommended Use

For a full initial repository run, load:

- `rikb-system-prompt.md`
- `rikb-ontology.md`
- `rikb-layout.md`
- `rikb-artifact-contracts.md`
- `rikb-agent-orchestration.md`
- `rikb-bootstrap-scaffold.md`
- `rikb-integrity-model.md`
- `rikb-health-workflow.md`
- `rikb-skill-interface.md`
- `retrieval-policy.yaml`
- `path-policy.yaml`
- `skills/core-skills.yaml`
- `prompts/README.md`
- `prompts/rikb-quick-start.md`

For focused follow-up work, load only:

- `rikb-system-prompt.md`
- `rikb-agent-orchestration.md`
- `retrieval-policy.yaml`, when repository-local RIKB context must be selected
- `rikb-integrity-model.md`, when evidence, validation, provenance, conflict, revalidation, lineage, or `/update` behavior is involved
- `rikb-health-workflow.md`, when the task concerns RIKB health, hygiene, drift, snapshots, references, retrieval cost, or self-maintenance
- `rikb-skill-interface.md`, when input begins with `/`
- `skills/core-skills.yaml`, when command or alias resolution is needed
- the artifact-specific document required for the task

## Retrieval Model

Golden RIKB uses task-proportional retrieval by default.

The canonical machine-readable policy is [RIKB Retrieval Policy](retrieval-policy.yaml). It defines:

- Tier 0 minimal or skipped retrieval for trivial localized edits.
- Tier 1 targeted retrieval as the default for most tasks.
- Tier 2 expanded retrieval for cross-cutting or ambiguous work.
- Tier 3 full scans only for refreshes, rebuilds, audits, schema or ontology changes, explicit full-analysis requests, or proven targeted-retrieval failure.

Agents should start with the local `rikb/index.yaml`, load `rikb/path-policy.yaml` only when path resolution or portability matters, select a small number of relevant indexed artifacts, inspect source files, and expand only when evidence shows the initial context is insufficient.


## Portability Model

Golden-derived repository RIKBs must be portable by construction.

Repository-local active metadata must not depend on absolute paths from the machine where the RIKB was created. Store repository-internal locations as repo-relative paths and store repository roots as runtime anchors.

Default active path model:

```yaml
repository:
  repo_root_anchor: ${runtime:repo_root}
  retrieval_policy: retrieval-policy.yaml
  path_policy: path-policy.yaml
```

Use `repo_relative_path` for files inside the target repository and `anchored_path` for configurable external locations. Absolute paths may appear only in clearly marked historical provenance, command logs, or generated runtime artifacts.

The canonical portable-path rules live in [RIKB Path Policy](path-policy.yaml). The path-reference contract is defined in [RIKB Artifact Contracts](rikb-artifact-contracts.md).

## Skill-First Interface

Golden RIKB supports a slash command interface for explicit skill intent.

When input begins with `/`, agents should prioritize RIKB skill resolution before treating the input as general natural language.

Core examples:

- `/skills`
- `/init`
- `/start`
- `/update`
- `/refresh`
- `/health`
- `/validate`
- `/refactor`
- `/overview`
- `/brainstorm`
- `/plan`
- `/compare`
- `/impact`
- `/query/trace-flow`
- `/safe/refactor`

The `/` interface is a user-facing entry point into the existing RIKB skill architecture. It does not replace natural-language interaction.

## Epistemic Integrity

Golden RIKB treats knowledge as evidence-bearing, provenance-aware, temporally bounded, revalidatable, and reconcilable.

Knowledge is not authoritative merely because RIKB contains it.

Use [RIKB Epistemic Integrity Model](rikb-integrity-model.md) when working with claims, evidence, source authority, validation, verification, confidence, stale knowledge, conflicting sources, lineage, semantic idempotency, or self-integrity. Use [RIKB Health Workflow](rikb-health-workflow.md) when the RIKB itself is the subject of analysis or maintenance.

## Product Boundary

RIKB is the product model.

The ontology is the reasoning model.

`golden_rikb` is the canonical reusable specification.

`rikb/` is the persistent repository-local intelligence store produced from that specification.

## Private-case review and team upgrades

Use `$rikb-upgrade` from an initialized host with the current standalone rikb-init package installed. Use `$vault-sanitize` before generating potentially sensitive reports and `$vault-review` for human disclosure decisions. From a host, run `python3 rikb/tools/rikb_vault.py baseline` to inspect indexed evidence and reports, or `staged` in an existing pre-commit hook. In CI, run the baseline command after checkout. Local vault contents are ignored and should never be published.

Maintainers can point their personal `skills/rikb-init` entry directly at Golden’s `skills/adapters/rikb-init/`. In an initialized host, `$rikb-upgrade` uses the live Golden launcher through that link. Packaged installations continue to use the bundled launcher.
