# RIKB Artifact Contracts

## Installed skill assets

Follow [Codex integration](rikb-codex-skills.md) when registering installed framework assets. `framework/installation.json` uses schema `rikb-codex-installation.v1` and `files` records containing `repo_relative_path` and `sha256`; it inventories methodology/adapter bytes, not knowledge claims. RIKB index and manifest entries use paths relative to `rikb/`, while host instruction and skill paths are recorded in repository inventory as `repo_relative_path`. Framework resources and historical snapshots should be excluded from default retrieval and selected only when relevant.

Snapshots for distinct executions on one date use distinct `snapshots/YYYY_MM_DD/<execution_id>/` paths. Preserve prior content and provenance. Knowledge changes reconcile index, manifest, derived views, validation and history; read-only skill use does not create artificial history.


## Purpose

This document defines the stable contracts used by RIKB artifacts.

The goal is to make each repository-local `rikb/` usable as a persistent knowledge base for AI systems, humans, automation, graph traversal, and future repository intelligence tooling. These contracts are defined by `golden_rikb` and instantiated inside each analyzed repository.

---

## Stable IDs

Every meaningful entity receives a persistent identifier.

Recommended prefixes:

```text
REPO     Repository identity
DIR      Directory inventory item
FILE     File inventory item
MOD      Module or package
COMP     Logical component
SVC      Service
TECH     Technology
CLOUD    Cloud service
DEP      Dependency
WF       Workflow
SKILL    RIKB skill
CMD      User-facing command
ALIAS    Skill alias
MODIF    Skill modifier
RES      Infrastructure or cloud resource
TRUST    Trust boundary
ARCH     Architecture model item
DATA     Data-flow item
CTRL     Control-flow item
FIND     Finding
RISK     Risk
STR      Strength
DEBT     Technical debt item
OPP      Opportunity
REM      Remediation item
EVID     Evidence item
SRC      Source item
CLAIM    Knowledge claim
VERIF    Verification item
CONFLICT Conflict item
LINEAGE  Lineage item
METRIC   Metric item
SNAP     Snapshot record
```

Examples:

```text
REPO-001
COMP-014
FILE-102
TECH-008
ARCH-003
WF-005
FIND-041
RISK-011
REM-009
EVID-052
```

IDs should remain stable across RIKB executions whenever possible.

---

## Manifest Contract

`rikb/manifest.yaml` is the root metadata record.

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
  execution_mode:
  analysis_date:
  ontology_version:
  prompt_version:
  agent:
statistics:
  entities:
  findings:
  risks:
  remediations:
  evidence_items:
generated_artifacts:
  - path:
    type:
    last_updated:
analysis_history:
  - execution_id:
    date:
    commit:
    summary:
last_updated:
```


---

## Path Reference Contract

Repository-local RIKB artifacts must be portable across checkout locations.

Use these fields consistently:

```yaml
repo_root_anchor: ${runtime:repo_root}
repo_relative_path: src/example/file.py
anchored_path: ${repo_parent}/external-output/example
resolved_from: ${repo_root}/src/example/file.py
```

Rules:

- Use `repo_relative_path` for paths inside the analyzed repository.
- Use `anchored_path` for paths outside the repository when the location is controlled by configuration.
- Use `resolved_from` to document how a path should resolve without storing a machine-specific absolute path as the active source of truth.
- Do not use `root_path` for active repository metadata.
- Do not store local absolute paths such as `/Users/...` or `/home/...` in active RIKB metadata.
- Absolute paths are acceptable only in clearly marked historical provenance, old command logs, or generated runtime artifacts.

`path-policy.yaml` owns repository-local path rules and validator configuration. Repository-specific anchors belong in the local `path-policy.yaml`, not in Golden contracts.

---

## Index Contract

`rikb/index.yaml` is the master registry.

Index entries should contain enough metadata for `retrieval-policy.yaml` to select relevant artifacts without blindly scanning every report, snapshot, relationship, or historical record.

```yaml
entities:
  - id:
    type:
    name:
    path:
    status:
    last_seen:
    retrieval:
      scope:
      subsystem:
      tags: []
      relevant_paths: []
      retrieval_priority: normal
      estimated_retrieval_cost: low
      freshness: unknown
    relationships:
      - target_id:
        relationship_type:
artifacts:
  - path:
    artifact_type:
    retrieval:
      scope:
      subsystem:
      tags: []
      relevant_paths: []
      retrieval_priority: normal
      estimated_retrieval_cost: low
      freshness: unknown
      default_retrieval: true
    lifecycle:
      state: current|historical|superseded|stale|broken|unknown
      authority: source_of_truth|derived|historical|superseded|unknown
      superseded_by:
      note:
    owns_entities:
      - id:
    depends_on:
      - path:
unresolved_references:
  - source:
    target:
    reason:
```

Retrieval metadata is optional for backward compatibility. When absent, readers should use these defaults:

```yaml
scope: repository
subsystem:
tags: []
relevant_paths: []
retrieval_priority: normal
estimated_retrieval_cost: low
freshness: unknown
default_retrieval: true
```

Use `default_retrieval: false` for high-cost historical, stale, superseded, or archival records that should remain available but should not be loaded during ordinary targeted retrieval.

Use only retrieval metadata that helps selection. Do not add repository-specific taxonomy to Golden contracts.

### Artifact Lifecycle Metadata

Use lifecycle metadata when an artifact's authority affects retrieval or maintenance.

```yaml
lifecycle:
  state: current|historical|superseded|stale|broken|unknown
  authority: source_of_truth|derived|historical|superseded|unknown
  superseded_by:
  note:
```

Lifecycle metadata classifies knowledge; it does not delete it. Historical and superseded records may preserve provenance while being excluded from default retrieval.

---

## Finding Contract

Every finding should preserve the ontology reasoning chain.

```yaml
id: FIND-001
dimension:
aspect:
status: open
observation:
evidence:
  - EVID-001
interpretation:
comparison:
impact:
  maintainability:
  security:
  reliability:
  scalability:
  onboarding:
  operations:
  portfolio_value:
confidence:
severity:
priority:
relates_to:
  components: []
  files: []
  risks: []
  remediation: []
  reports: []
  ontology: []
created_at:
last_updated:
```

---

## Evidence Contract

Every conclusion should map to evidence.

```yaml
id: EVID-001
type: file|directory|workflow|terraform|documentation|test|configuration|inference
source:
  file:
  line:
  heading:
  selector:
quote_or_summary:
observed_at:
confidence:
used_by:
  - FIND-001
```

If evidence is unavailable, record an assumption or unknown.

---

## Source Contract

Use source records when a claim depends on source authority, recency, scope, or provenance.

```yaml
id: SRC-001
type: implementation|configuration|documentation|test|schema|runtime|generated_artifact|external_source|repository_structure|git_metadata
path:
authority_scope:
  - architecture
  - behavior
  - deployment
  - security
  - documentation
recency:
observed_at:
version_or_commit:
limitations:
related_evidence:
  - EVID-001
```

Source authority is contextual. Do not treat a source as globally authoritative for every claim.

---

## Claim Contract

Use claim records for meaningful assertions that affect findings, risks, architecture, remediation, maturity, safety, or future automation.

Do not create claim records for every trivial observation.

```yaml
id: CLAIM-001
statement:
claim_type: architecture|behavior|security|quality|dependency|workflow|deployment|documentation|maturity|risk|remediation
state: unknown|observed|supported|corroborated|verified|conflicting|stale|superseded|invalidated|unverifiable
source_ids:
  - SRC-001
evidence_ids:
  - EVID-001
verification_ids:
  - VERIF-001
confidence: High|Medium|Low|Unknown
authority_context:
risk_if_wrong: low|moderate|high|destructive
temporal:
  observed_at:
  verified_at:
  valid_for_source_commit:
  stale_after:
lineage:
  supersedes:
  superseded_by:
  invalidated_by:
relates_to:
  findings: []
  risks: []
  remediations: []
  reports: []
  ontology: []
created_at:
last_updated:
```

Confidence must be based on evidence and verification quality, not model certainty.

---

## Verification Contract

Use verification records when a claim requires explicit validation or verification.

```yaml
id: VERIF-001
claim_id: CLAIM-001
strategy: structural|referential|semantic|cross_source|behavioral|runtime|historical
method:
inputs:
  - EVID-001
result: passed|failed|inconclusive|not_run
verified_at:
verified_by:
limitations:
risk_level: low|moderate|high|destructive
```

Verification depth should be proportional to the consequence of being wrong.

---

## Conflict Contract

Use conflict records when evidence sources disagree and the disagreement affects important knowledge.

```yaml
id: CONFLICT-001
claims:
  - CLAIM-001
  - CLAIM-002
sources:
  - SRC-001
  - SRC-002
evidence:
  - EVID-001
  - EVID-002
classification: conflicting_sources|stale_knowledge|repository_evolution|source_corruption|generated_data_corruption|previous_interpretation_error|incomplete_previous_analysis|newly_available_evidence
resolution_status: unresolved|resolved|deferred|superseded|invalidated
reconciliation:
  decision:
  rationale:
  preserved_lineage:
created_at:
last_updated:
```

Do not silently choose one source when evidence conflicts.

---

## Lineage Contract

Use lineage records when knowledge changes in a way that matters for future reasoning.

```yaml
id: LINEAGE-001
previous_claim: CLAIM-001
current_claim: CLAIM-002
change_type: superseded|invalidated|refined|merged|split|reinterpreted
reason:
triggering_evidence:
  - EVID-003
triggering_source:
  - SRC-002
changed_at:
changed_by:
repository_commit:
framework_version:
ontology_version:
```

Preserve lineage when it explains why current knowledge replaced previous knowledge.

Avoid lineage noise for meaningless cosmetic changes.

---

## Remediation Contract

Every improvement finding should have remediation when appropriate.

```yaml
id: REM-001
finding_id: FIND-001
objective:
implementation_strategy:
estimated_effort:
dependencies:
  - id:
risk_of_change:
expected_benefit:
validation_steps:
  - step:
success_criteria:
follow_up_opportunities:
  - opportunity:
status: proposed|planned|in_progress|complete|deferred
priority:
created_at:
last_updated:
```

---

## Relationship Contract

Use explicit relationship types.

Recommended relationship types:

```text
contains
implements
depends_on
calls
configures
deploys
secures
observes
produces
consumes
validates
risks
remediates
evidences
derived_from
observed_by
supported_by
validated_by
verified_by
established_at
invalidates
requires_revalidation
supersedes
replaces
relates_to
```

Example:

```yaml
id: FIND-041
relates_to:
  components:
    - COMP-012
  files:
    - FILE-089
  risks:
    - RISK-004
  remediation:
    - REM-008
  reports:
    - reports/security.md
  ontology:
    - ARCH-002
```

---

## Confidence Contract

Use consistent confidence language.

```text
High       Evidence is direct and sufficient.
Medium     Evidence is partial but persuasive.
Low        Evidence is indirect or incomplete.
Unknown    Evidence is unavailable.
```

Confidence must be based on evidence quality, not model certainty.

---

## Status Lifecycle

Knowledge should evolve rather than disappear.

Recommended statuses:

```text
active
open
resolved
accepted
deferred
observed
supported
corroborated
verified
conflicting
superseded
stale
invalidated
unverifiable
deprecated
archived
historical
broken
unknown
```

When an item becomes stale, record why. Prefer classification before deletion: stale is not useless, historical is not invalid, and superseded is not permission to delete provenance.

## Private case handling

Exclude `rikb/vault/` from scans, retrieval, snapshots, indexes and report generation. Route suspected sensitive material to `$vault-sanitize` before writing any public artifact. Only `$vault-review` releases a human-approved excerpt and destination. Published opaque case IDs remain valid when private evidence is unavailable in a clone.
