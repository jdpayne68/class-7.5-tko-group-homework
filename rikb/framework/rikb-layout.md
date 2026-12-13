# RIKB Directory Layout

## Agent integration outside the knowledge store

The host project owns `.agents/skills/rikb-*/SKILL.md` and its `AGENTS.md` integration. The knowledge store owns `framework/` (pinned methodology and installation inventory), `schemas/` (validator schemas), and `tools/` (local validators). These are supporting assets, not project observations. See [Codex integration](rikb-codex-skills.md) for installation, index registration, retrieval exclusions, and portable path rules.


## Purpose

This document defines the canonical repository-local `rikb/` file structure.

The local `rikb/` directory is the analyzed repository's persistent intelligence store. It is designed for both humans and AI systems, with Markdown reports for engineering understanding and YAML/JSON artifacts for structured reasoning.

This layout is generated inside target repositories. It is distinct from `golden_rikb`, which stores the reusable canonical methodology and prompt resources.

---

## Canonical Layout

```text
rikb/
|
├── README.md
├── manifest.yaml
├── index.yaml
├── retrieval-policy.yaml
├── path-policy.yaml
├── validation.yaml
|
├── reports/
│   ├── executive-summary.md
│   ├── repository-intelligence.md
│   ├── architecture.md
│   ├── security.md
│   ├── quality.md
│   ├── engineering-roadmap.md
│   ├── portfolio-assessment.md
│   ├── maturity-assessment.md
│   └── engineering-dashboard.md
|
├── entities/
│   ├── repository.yaml
│   ├── components.yaml
│   ├── services.yaml
│   ├── technologies.yaml
│   ├── cloud-services.yaml
│   ├── dependencies.yaml
│   ├── workflows.yaml
│   ├── resources.yaml
│   └── trust-boundaries.yaml
|
├── ontology/
│   ├── architecture.yaml
│   ├── domain-model.yaml
│   ├── execution-model.yaml
│   ├── data-flow.yaml
│   ├── control-flow.yaml
│   ├── dependency-model.yaml
│   ├── responsibility-model.yaml
│   └── repository-taxonomy.yaml
|
├── findings/
│   ├── findings.yaml
│   ├── risks.yaml
│   ├── strengths.yaml
│   ├── technical-debt.yaml
│   ├── opportunities.yaml
│   └── evidence.yaml
|
├── remediation/
│   ├── backlog.yaml
│   ├── roadmap.yaml
│   ├── quick-wins.yaml
│   ├── implementation-phases.yaml
│   ├── maturity-progression.yaml
│   ├── success-criteria.yaml
│   └── next-actions.yaml
|
├── inventory/
│   ├── directories.yaml
│   ├── files.yaml
│   ├── modules.yaml
│   ├── packages.yaml
│   ├── environments.yaml
│   └── assets.yaml
|
├── graphs/
│   ├── dependency-graph.json
│   ├── component-graph.json
│   ├── ownership-graph.json
│   ├── workflow-graph.json
│   ├── trust-graph.json
│   └── architecture-graph.json
|
├── metrics/
│   ├── health.yaml
│   ├── scorecard.yaml
│   ├── maturity.yaml
│   ├── technical-debt.yaml
│   ├── trends.yaml
│   └── history.yaml
|
├── evidence/
│   ├── observations.yaml
│   ├── sources.yaml
│   ├── claims.yaml
│   ├── citations.yaml
│   ├── verification.yaml
│   ├── conflicts.yaml
│   ├── lineage.yaml
│   ├── assumptions.yaml
│   ├── unknowns.yaml
│   └── confidence.yaml
|
├── schemas/                        # optional local schema copies or extensions
│   ├── path-reference.schema.yaml
│   └── retrieval-policy.schema.yaml
|
├── tools/                          # optional local validation/bootstrap helpers
│   ├── rikb_health_check.py
│   ├── rikb_validate_paths.py
│   └── rikb_validate_retrieval_policy.py
|
├── skills/                         # optional repository-local extensions
│   └── skills.yaml
|
└── snapshots/
    ├── YYYY_MM_DD/
    └── ...
```

---

## What Is New Versus The Existing Prompt System

The previous prompt system established:

- repository ontology dimensions
- finding schema
- remediation schema
- weighted scorecard
- maturity assessment
- portfolio evaluation
- engineering dashboard

RIKB adds:

- persistent repository memory under repo-local `rikb/`
- stable entity identifiers
- structured machine-readable artifacts
- linked knowledge relationships
- incremental enrichment
- historical trend tracking
- snapshots
- manifest and index files
- artifact integrity validation

The ontology remains the reasoning model. RIKB becomes the productized knowledge store.

---

## Artifact Responsibilities

### Root Files

`README.md` explains how to read and use the RIKB.

`manifest.yaml` is the root metadata record.

`index.yaml` is the master registry of entity IDs, artifact paths, cross-references, and optional retrieval metadata.

`retrieval-policy.yaml` defines task-proportional retrieval tiers, default targeted loading behavior, escalation signals, stop rules, and index metadata defaults. It is the canonical repository-local source for deciding how much RIKB context to load.


### Path Policy

`path-policy.yaml` defines how the repository-local RIKB stores and resolves paths. Active RIKB metadata should use `${runtime:repo_root}`, `repo_relative_path`, and configurable anchors instead of hardcoded local absolute paths.

### Validation

`validation.yaml` records validation status, unresolved references, stale knowledge checks, portability/integrity checks, health-check results, and non-destructive remediation recommendations that have been run against the local RIKB.

### Schemas And Tools

Schemas and tools are optional local copies or extensions used to validate repository-local artifacts. They should inherit Golden contracts and may be omitted when the Golden tooling is invoked externally. `rikb_health_check.py` is the portable read-only health check for YAML parsing, index/manifest reference resolution, retrieval hygiene warnings, and orphaned RIKB file discovery.

### Reports

Human-readable Markdown reports. These are derived from structured knowledge and should not contain important claims that cannot be traced to structured evidence.

### Entities

Canonical repository model. This is where the AI tracks components, files, services, dependencies, workflows, resources, and trust boundaries.

### Ontology

Structured representation of architectural, behavioral, dependency, control-flow, and taxonomy models inferred from repository evidence.

### Findings

Current and historical findings, risks, strengths, technical debt, opportunities, and evidence relationships.

### Remediation

Actionable improvement system: backlog, roadmap, quick wins, implementation phases, maturity progression, success criteria, and next actions.

### Inventory

Repository contents and physical structure: directories, files, modules, packages, environments, and assets.

### Graphs

JSON graph representations for future automation, visualization, retrieval, and relationship traversal.

### Metrics

Health, scorecard, maturity, technical debt, trends, and history.

### Evidence

Observations, sources, claims, citations, verification records, conflicts, lineage, assumptions, unknowns, and confidence tracking.

Not every observation needs a claim record. Use claims, sources, verification, conflicts, and lineage where the assertion affects findings, risks, architecture, remediation, maturity, safety, or future automation.

### Skills

Optional repository-local skill extensions.

Repository-local skills may add aliases, workflows, or repository-specific behavior, but must inherit Golden RIKB slash intent, alias resolution, modifier composition, safety behavior, and validation expectations.

Repository-local skills should extend Golden RIKB rather than redefining core skills.

### Snapshots

Time-based history of RIKB state. Snapshots preserve longitudinal repository evolution.
