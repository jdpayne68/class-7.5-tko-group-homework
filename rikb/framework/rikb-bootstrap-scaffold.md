# RIKB Bootstrap Scaffold

## Host skill scaffold

In addition to the knowledge scaffold below, bootstrap installs `TARGET_REPOSITORY_ROOT/.agents/skills/rikb-*/SKILL.md`, merges host instruction guidance, and retains the pinned methodology under `rikb/framework/`. Copy `schemas/` with validators so the retrieval validator can validate the local policy. Follow [Codex integration](rikb-codex-skills.md), including metadata registration and conflict preservation. This integration must live at the host project scope; a nested `rikb/.agents/` alone is insufficient.


## Purpose

This document defines the minimum useful repository-local `rikb/` scaffold for a new repository.

Use this when running RIKB Bootstrap Mode against a target repository. This creates or updates `rikb/` in the target repository; it does not create or modify `golden_rikb`.

---

## Minimum Bootstrap Artifacts

A new RIKB should create at least:

```text
rikb/
├── README.md
├── manifest.yaml
├── index.yaml
├── retrieval-policy.yaml
├── path-policy.yaml
├── validation.yaml
├── reports/
│   ├── executive-summary.md
│   ├── repository-intelligence.md
│   └── engineering-dashboard.md
├── entities/
│   └── repository.yaml
├── inventory/
│   ├── directories.yaml
│   └── files.yaml
├── findings/
│   ├── findings.yaml
│   ├── risks.yaml
│   ├── strengths.yaml
│   └── evidence.yaml
├── remediation/
│   ├── backlog.yaml
│   └── next-actions.yaml
├── metrics/
│   ├── health.yaml
│   └── history.yaml
├── evidence/
│   ├── observations.yaml
│   ├── assumptions.yaml
│   └── unknowns.yaml
├── tools/
│   ├── rikb_health_check.py
│   ├── rikb_validate_paths.py
│   └── rikb_validate_retrieval_policy.py
└── snapshots/
```

The full layout in `rikb-layout.md` can be created immediately or expanded incrementally.

When creating the full layout, include the epistemic integrity evidence files defined in `rikb-layout.md` and `rikb-integrity-model.md`, including source, claim, verification, conflict, and lineage artifacts.

---

## RIKB README Template

The links in this template are intended to resolve inside the generated repository-local `rikb/` directory after bootstrap. They are scaffold examples, not links to files inside `golden_rikb`.

```markdown
# Repository Intelligence Knowledge Base (RIKB)

This directory is the canonical repository intelligence store for this project.

It is maintained by AI-assisted repository intelligence workflows and contains both human-readable reports and machine-readable structured knowledge.

## Start Here

- [Executive Summary](reports/executive-summary.md)
- [Repository Intelligence](reports/repository-intelligence.md)
- [Engineering Dashboard](reports/engineering-dashboard.md)

## Core Structured Artifacts

- [Manifest](manifest.yaml)
- [Index](index.yaml)
- [Retrieval Policy](retrieval-policy.yaml)
- [Path Policy](path-policy.yaml)
- [Repository Entity](entities/repository.yaml)
- [Findings](findings/findings.yaml)
- [Next Actions](remediation/next-actions.yaml)

## Retrieval

Use task-proportional retrieval by default. Start with [Index](index.yaml), load [Path Policy](path-policy.yaml) only when path resolution or portability matters, and select a small number of relevant indexed artifacts before expanding. Full scans are reserved for refreshes, rebuilds, audits, schema or ontology changes, explicit full-analysis requests, or proven targeted-retrieval failure. See [Retrieval Policy](retrieval-policy.yaml).

## Path Portability

Active RIKB metadata uses runtime anchors and repo-relative paths. The repository root is represented as `${runtime:repo_root}` rather than a stored local absolute path. See [Path Policy](path-policy.yaml).

```

---

## Initial Manifest Template

```yaml
rikb_version: "1.0"
repository:
  id: REPO-001
  name:
  repo_root_anchor: ${runtime:repo_root}
  retrieval_policy: retrieval-policy.yaml
  path_policy: path-policy.yaml
  remote_url:
  branch:
  commit:
analysis:
  execution_id:
  execution_mode: bootstrap
  analysis_date:
  ontology_version: "1.0"
  prompt_version: "1.0"
  agent:
statistics:
  entities: 0
  findings: 0
  risks: 0
  remediations: 0
  evidence_items: 0
generated_artifacts: []
analysis_history: []
last_updated:
```


---

## Initial Retrieval Policy Template

Copy `golden_rikb/retrieval-policy.yaml` into the generated repository-local `rikb/retrieval-policy.yaml`. It is the canonical local policy for task classification, retrieval tiers, escalation signals, stop rules, and optional index retrieval metadata.

---

## Initial Validation Template

```yaml
schema: rikb-validation.v1
status: current
purpose: Record repository-local RIKB validation, health checks, unresolved references, and maintenance recommendations.

health_dimensions:
  structure: unknown
  metadata: unknown
  references: unknown
  ontology: unknown
  provenance: unknown
  snapshots: unknown
  indexes: unknown
  retrieval: unknown
  contradictions: unknown
  completeness: unknown

tooling:
  yq:
    available: unknown
    last_run:
  yamllint:
    available: unknown
    last_run:

latest_checks: []
unresolved_references: []
stale_or_historical_records: []
non_destructive_recommendations: []
```

## Initial Path Policy Template

```yaml
schema: rikb-path-policy.v1
status: current
purpose: Keep repository-local RIKB paths portable when the repository is moved.

anchors:
  repo_root:
    value: "${runtime:repo_root}"
    resolution: Resolve from the current repository checkout at runtime, not from a stored absolute path.
  repo_parent:
    value: "${repo_root}/.."

rules:
  active_repo_paths: Store repository-internal paths relative to repo root.
  active_external_paths: Store external paths with configurable anchors instead of local absolute paths.
  root_path_fields: Use repo_root_anchor instead of hardcoded root_path for active RIKB metadata.
  historical_paths: Absolute paths may remain only when clearly part of historical provenance, old reports, or old command logs.
  generated_runtime_paths: Generated runtime artifacts may contain resolved absolute paths when marked as generated output.

preferred_fields:
  repository_root:
    field: repo_root_anchor
    value: "${runtime:repo_root}"
  internal_path:
    field: repo_relative_path
    example: src/package/module.py
  external_path:
    field: anchored_path
    example: ${repo_parent}/repository_outputs/<run-id>

validation:
  command: python3 tools/rikb_validate_paths.py
  active_path_globs:
    - rikb/*.yaml
    - rikb/*.json
    - rikb/*.md
    - rikb/**/*.yaml
    - rikb/**/*.json
    - rikb/**/*.md
  disallow_active_local_absolute_paths: true
  local_absolute_path_prefixes:
    - /Users/
    - /home/
  allowed_historical_context:
    - historical
    - provenance
    - old
    - command log
    - generated runtime
```

---

## Initial Health Tooling

When local tools are copied into `rikb/tools/`, include:

```text
tools/rikb_health_check.py
tools/rikb_validate_paths.py
tools/rikb_validate_retrieval_policy.py
```

`rikb_health_check.py` must remain read-only. It may use `yq` and `yamllint` when available, but must degrade gracefully when optional tools are missing.

## Initial Index Template

```yaml
entities: []
artifacts:
  - path: manifest.yaml
    artifact_type: manifest
    retrieval:
      scope: repository
      tags:
        - identity
        - freshness
      relevant_paths: []
      retrieval_priority: high
      estimated_retrieval_cost: low
      freshness: current
    owns_entities: []
    depends_on: []
  - path: retrieval-policy.yaml
    artifact_type: retrieval_policy
    retrieval:
      scope: repository
      tags:
        - retrieval
        - policy
        - context-efficiency
      relevant_paths: []
      retrieval_priority: high
      estimated_retrieval_cost: low
      freshness: current
    owns_entities: []
    depends_on: []
  - path: path-policy.yaml
    artifact_type: path_policy
    retrieval:
      scope: repository
      tags:
        - paths
        - portability
        - generated-artifacts
      relevant_paths: []
      retrieval_priority: high
      estimated_retrieval_cost: low
      freshness: current
    owns_entities: []
    depends_on:
      - retrieval-policy.yaml
  - path: entities/repository.yaml
    artifact_type: entity_store
    retrieval:
      scope: repository
      tags:
        - repository
        - identity
      relevant_paths: []
      retrieval_priority: high
      estimated_retrieval_cost: low
      freshness: unknown
    owns_entities:
      - REPO-001
    depends_on:
      - manifest.yaml
unresolved_references: []
```

---

## Initial Repository Entity Template

```yaml
id: REPO-001
type: repository
name:
purpose:
audience:
repository_type:
execution_model:
trust_boundary:
technology_stack: []
cloud_services: []
languages: []
frameworks: []
deployment_model:
security_model:
cicd_model:
maturity:
portfolio_value:
evidence: []
confidence:
last_updated:
```

---

## Bootstrap Completion Criteria

Bootstrap is complete when:

- repository-local `rikb/` exists.
- `manifest.yaml` exists and identifies the repository without storing a local absolute root path.
- `index.yaml` exists and registers initial artifacts.
- `retrieval-policy.yaml` exists and defines task-proportional retrieval rules.
- `path-policy.yaml` exists and defines portable path rules.
- baseline repository inventory exists.
- first-pass repository profile exists.
- initial findings, risks, strengths, and next actions are recorded.
- executive summary and engineering dashboard exist.
- unknowns and assumptions are explicitly recorded.
- validation.yaml exists and can record health-check outcomes.
- optional health tooling is available locally or clearly documented as externally invokable from Golden RIKB.
