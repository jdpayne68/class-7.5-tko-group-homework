# RIKB Health Workflow

## Purpose

RIKB health is the maintenance workflow for the knowledge base itself. It is not a general repository code-quality audit. It checks whether repository intelligence remains coherent, portable, valid, retrievable, and properly separated between current and historical knowledge.

Use this workflow when the subject is the local `rikb/` system: metadata, ontology, references, provenance, snapshots, indexes, retrieval, lifecycle, or knowledge drift.

## Core Principle

```text
Question difficulty, repository health, code quality, and product behavior
are repository concerns.

RIKB health is the integrity of the intelligence layer that describes them.
```

Health analysis is read-only by default. Cleanup, migration, compaction, deletion, or ontology rewrites require a separate explicit maintenance action.

## Portable Workflow

```text
Discover RIKB architecture
  -> validate YAML/JSON structure
  -> validate index and manifest references
  -> classify lifecycle and authority
  -> find stale, broken, orphaned, or hidden intelligence
  -> evaluate ontology and terminology drift
  -> evaluate provenance and verification state
  -> evaluate retrieval cost and default retrieval noise
  -> identify missing current knowledge
  -> produce risk-ranked remediation
  -> optionally perform a separate targeted repair
```

## Health Dimensions

Use these dimensions for repository-local `rikb/` health checks:

```yaml
health_dimensions:
  structure: required directories, root files, schemas, tools, and reports exist
  metadata: YAML/JSON parses and uses expected fields consistently
  references: indexed paths, source paths, evidence paths, and relationships resolve
  ontology: entity types, relationship types, names, and hierarchy remain coherent
  provenance: claims can trace to source, evidence, validation, and time
  snapshots: history is classified and does not contaminate default retrieval
  indexes: index and manifest select current knowledge without broken entries
  retrieval: high-value current records are cheap to find; cold history is not loaded by default
  contradictions: conflicting claims are preserved, classified, and reconciled intentionally
  completeness: major current repository systems are represented enough for future agents
```

## Lifecycle And Authority States

Prefer lifecycle classification over deletion.

```text
current
historical
superseded
stale
broken
unknown
```

Use epistemic states from `rikb-integrity-model.md` for claim trust:

```text
observed
inferred
supported
corroborated
tested
confirmed
conflicting
invalidated
unverifiable
```

Guiding rule:

```text
stale != useless
historical != invalid
superseded != delete
```

Historical material may preserve provenance while being excluded from default retrieval.

## Tooling Layers

When available, use YAML tools as the first structural layer, not as the entire health system.

```text
YAML syntax and style
  -> yq / yamllint
  -> schema and metadata validation
  -> reference validation
  -> provenance and ontology validation
  -> retrieval and lifecycle analysis
```

### `yq`

Use `yq` for targeted metadata interrogation before loading large artifacts into context. Examples are schema-dependent, but common query goals include:

- list indexed artifact paths
- filter current versus historical artifacts
- inspect retrieval metadata
- count status or lifecycle values
- identify missing fields
- select low-cost high-priority records

If `yq` is unavailable, agents may fall back to existing scripts, simple text inspection, or direct targeted file reads. Do not fail the workflow solely because `yq` is missing.

### `yamllint`

Use `yamllint` for YAML syntax and style checks when available. Treat formatting warnings as lower priority than parse failures, broken references, stale authority, or semantic drift.

If `yamllint` is unavailable, record that syntax/style linting was not run and continue with available validation.

## Standard Workflows

### `rikb health` / `/health`

Purpose: produce a read-only health assessment of local `rikb/`.

Scope: structure, metadata, references, ontology, provenance, snapshots, indexes, retrieval, contradictions, and completeness.

Output: concise health verdict, critical findings, stale/orphaned intelligence, retrieval-risk assessment, and risk-ranked remediation.

Mutation: none.

### `rikb validate` / `/validate`

Purpose: run structural and referential checks that can be automated.

Scope: YAML/JSON parse, index/manifest path resolution, portable paths, retrieval policy shape, required root files, and known schema rules.

Output: pass/fail plus warnings.

Mutation: none.

### `rikb repair`

Purpose: perform an explicit, targeted maintenance action after health analysis identifies a safe fix.

Scope: small metadata corrections, lifecycle marking, path typo fixes, index updates, or validation tooling updates.

Output: changed files, validation results, and provenance record.

Mutation: allowed only when explicitly requested.

## Trigger Conditions

Run health analysis when:

- major repository restructuring occurred
- large migrations changed source paths or architecture
- RIKB ingestion added many snapshots or reports
- ontology, schema, or retrieval policy changed
- path renaming or package-layout changes occurred
- retrieval quality drops or context cost increases
- agents find contradictory or stale RIKB records
- a mature repository needs periodic knowledge-base maintenance

## Retrieval Efficiency Rule

Prefer:

```text
query metadata first
  -> identify relevant records
  -> load only needed artifacts
  -> inspect source evidence
```

over:

```text
load entire RIKB
  -> search mentally
  -> discard most context
```

The goal is the smallest sufficient evidence set with the highest useful authority and preserved provenance.

## Progressive Scale

Small repositories:

- required files exist
- YAML parses
- index paths resolve
- portable paths are respected

Growing repositories:

- snapshot lifecycle is classified
- stale records are marked
- default retrieval excludes cold history
- provenance links important claims to evidence

Large or mature repositories:

- ontology drift is reviewed
- contradiction records are reconciled
- retrieval cost hotspots are reduced
- lifecycle and authority states are enforced
- health checks run periodically

## Minimum Health Report

A health report should include:

```text
Executive health verdict
Architecture map
Critical findings
Stale / broken / orphaned intelligence
Snapshot assessment
Ontology drift assessment
Retrieval performance assessment
Missing intelligence
Risk-prioritized remediation plan
Recommended next phase
```

Do not delete, compact, archive, or rewrite records during the health report itself.
