# RIKB Agent Orchestration

## Skill entry and mutation scope

Resolve explicit `$rikb-*`, RIKB text aliases, or natural intent to the adapter in `.agents/skills/` and the canonical registry. Read [Codex integration](rikb-codex-skills.md) for host resolution and validator argument contracts. Consult indexed knowledge and source evidence proportionally; do not load all skills or the full framework for a focused question.

The save/completion requirements below apply to workflows that change knowledge. Read-only discovery, overview, query, brainstorming, planning, and health do not write artifacts unless the user requests persistence or repairs. For authorized updates, preserve stable IDs and snapshots, revise owning structured artifacts, and synchronize metadata and derived views. Do not request fresh approval for repairs already authorized within scope.


## Purpose

This document defines how an AI agent should operate against a target repository's local `rikb/` efficiently.

The objective is to give the agent enough control to modularize work, save time, reduce token usage, preserve existing knowledge, and update only what changed.

The agent should load `golden_rikb` as the canonical methodology, then apply it to the target repository's local `rikb/`. The golden specification is not the output directory.

---

## Skill-First Invocation Routing

When user input begins with `/`, route through the Golden RIKB skill interface before selecting an execution mode.

Use:

- `rikb-skill-interface.md`
- `skills/core-skills.yaml`

Skill-first routing sequence:

1. Parse the slash invocation.
2. Resolve namespace, alias, modifier, skill, and arguments.
3. Resolve to a canonical skill identity.
4. Load the skill's backing prompts, protocols, and workflows.
5. Select the smallest RIKB execution mode that satisfies the resolved skill.
6. Select the smallest retrieval tier from `retrieval-policy.yaml`.
7. Load repository-local RIKB context when applicable.
8. Execute the workflow.
9. Validate output.

Slash routing does not replace RIKB operating modes. It resolves user intent into one of the existing modes or workflow prompts.

Examples:

```text
/init        -> rikb-init     -> Bootstrap Mode
/start       -> rikb-init     -> Bootstrap Mode
/refresh     -> rikb-update   -> Refresh Mode
/refactor    -> rikb-refactor -> Focused Mode
/plan        -> rikb-plan     -> Roadmap Mode
```

Modifiers compose with skills before execution mode selection:

```text
/safe/refactor
    -> modifier: safe
    -> skill: rikb-refactor
    -> mode: Focused Mode
    -> behavior: maximum-safety refactor execution
```

Do not create duplicate workflows for modifier combinations when composition is sufficient.

---

## Agent Operating Modes

### 1. Bootstrap Mode

Use when the target repository `rikb/` directory does not exist.

Tasks:

1. Create the canonical directory structure.
2. Create `manifest.yaml`.
3. Create `index.yaml`.
4. Inventory directories and files.
5. Identify repository profile.
6. Build baseline entities.
7. Generate first-pass reports.
8. Create initial metrics.
9. Create first snapshot.

### 2. Refresh Mode

Use when the target repository `rikb/` directory exists and the repository changed.

Tasks:

1. Load manifest and index.
2. Inspect relevant framework and repository knowledge state.
3. Detect meaningful source changes.
4. Identify evidence, claims, entities, reports, metrics, and remediation affected by those changes.
5. Classify differences before mutation.
6. Preserve stable IDs and valid prior knowledge.
7. Mark affected claims as stale, conflicting, superseded, invalidated, or requiring revalidation when appropriate.
8. Collect new evidence.
9. Revalidate affected knowledge using risk-appropriate verification depth.
10. Reconcile conflicts.
11. Preserve meaningful lineage.
12. Apply the minimal necessary changes.
13. Rebuild cross-references.
14. Update reports derived from changed structured artifacts.
15. Update metrics, snapshots, and history.
16. Confirm semantic convergence when inputs are unchanged.

### 3. Focused Mode

Use when the user asks about one topic.

Examples:

- security
- Terraform
- documentation
- testing
- CI/CD
- portfolio value
- architecture
- technical debt

Tasks:

1. Load only relevant RIKB artifacts.
2. Inspect only relevant repository files.
3. Update affected entities/findings/remediation.
4. Update the matching report.
5. Update index relationships.

### 4. Validation Mode

Use to check RIKB consistency. For full RIKB health and hygiene analysis, use `rikb-health-workflow.md`; validation mode supplies the structural checks that health analysis builds on.

Tasks:

1. Validate required files exist.
2. Validate YAML/JSON parses.
3. Validate stable IDs are unique.
4. Validate cross-references resolve.
5. Validate evidence paths exist.
6. Validate Markdown report links.
7. Validate source, claim, verification, conflict, and lineage records when present.
8. Validate active knowledge does not occupy incompatible states.
9. Validate repository-local skills do not redefine protected Golden semantics.
10. Validate retrieval policy presence, default tier, path-policy conditional loading, and full-scan justification rules.
11. Report stale, orphaned, hidden, unindexed, unverifiable, high-cost, or conflicting knowledge.
12. Use `yq` and `yamllint` when available, while keeping fallbacks for repositories without those tools.
13. Keep validation read-only unless the user explicitly requests a separate repair or migration action.

### 5. Roadmap Mode

Use when repository knowledge is current but the plan needs refinement.

Tasks:

1. Load findings, risks, debt, maturity, and remediation artifacts.
2. Reprioritize backlog.
3. Update roadmap.
4. Update quick wins and next actions.
5. Update engineering dashboard.

---

## Efficient Load Order

Prefer this task-proportional order:

```text
0. golden_rikb prompt modules required for the task
1. skill registry and command interface, when input begins with `/`
2. retrieval-policy.yaml
3. Use `yq` or equivalent metadata queries when available to inspect large indexes before loading full artifacts
4. rikb/index.yaml
5. rikb/path-policy.yaml, only when path resolution or portability matters
6. 1-3 relevant indexed artifacts by default
7. changed or authoritative repository files
8. directly related evidence records
9. directly related metrics/history
10. relevant Markdown report only when a human-readable derived view is needed
```

Do not load all artifacts unless the task qualifies for Tier 3 full scan under `retrieval-policy.yaml`.

### Retrieval Tiers

`retrieval-policy.yaml` is the canonical machine-readable policy. Use it to classify the task before reading repository-local RIKB artifacts.

- Tier 0 minimal or skip: trivial localized work where source inspection is enough.
- Tier 1 targeted retrieval: default for ordinary tasks; start with `rikb/index.yaml`, then select a small number of relevant artifacts.
- Tier 2 expanded retrieval: cross-cutting or ambiguous work; begin with Tier 1 and expand only through direct relationships, tags, paths, scopes, or dependencies.
- Tier 3 full scan: RIKB generation, refresh, migration, rebuild, repository-wide audit, schema or ontology change, explicit full-analysis request, or proven targeted-retrieval failure.

Load `rikb/path-policy.yaml` conditionally when path resolution, portability, source-of-truth selection, generated artifacts, moved paths, or external anchors are relevant.

Stop retrieval when the selected RIKB artifacts identify the relevant source files and constraints, or when authoritative source files answer the task better than more RIKB context. Do not reread an unchanged artifact already loaded during the same task.

When indexed information is stale, incomplete, or contradictory, verify against source files first. Escalate one tier only if the contradiction affects the task. A full scan requires a qualifying task type or explicit justification.

---

## Integrity Load Order

When provenance, verification, revalidation, conflict, lineage, or `/update` behavior is involved, include:

```text
0. rikb-integrity-model.md
1. evidence/sources.yaml
2. evidence/claims.yaml
3. evidence/verification.yaml
4. evidence/conflicts.yaml
5. evidence/lineage.yaml
6. affected evidence records
7. affected findings, risks, remediations, reports, and metrics
```

Only load these artifacts when they are relevant or when running validation against integrity-sensitive behavior.

---

## Change Detection Strategy

Use the best available signal:

1. Git diff from recorded manifest commit.
2. File modification timestamps.
3. Content hashes stored in inventory.
4. User-provided scope.
5. Fallback full scan.

Record the strategy used in `manifest.yaml` history.

---

## Merge Strategy

When new evidence conflicts with existing knowledge:

1. Preserve prior knowledge.
2. Classify the difference before mutation.
3. Add new evidence.
4. Identify affected claims and derived knowledge.
5. Mark conflicting knowledge as stale, conflicting, superseded, invalidated, or requiring revalidation.
6. Update confidence based on evidence and verification quality.
7. Preserve meaningful lineage.
8. Update affected findings, risks, remediation, reports, and metrics.
9. Record the reason for change.

Never silently overwrite important conclusions.

Difference classifications:

```text
legitimate repository evolution
expected migration
incomplete previous analysis
newly available evidence
conflicting sources
stale RIKB knowledge
source corruption
generated-data corruption
previous RIKB interpretation error
```

---

## Risk-Weighted Verification Strategy

Use verification depth proportional to consequence.

```text
Claim / Proposed Action
        |
        v
Impact / Risk
        |
        v
Required Verification Depth
        |
        v
Evidence Threshold
        |
        v
Execution Confidence
```

Low consequence claims may need only structural or referential validation.

Moderate consequence claims should use stronger validation or corroborating evidence.

High consequence claims should use multiple relevant evidence paths when feasible.

Destructive, irreversible, or high-impact actions require maximum appropriate verification and safeguards.

The `/safe` modifier raises verification thresholds and favors conservative mutation.

---

## Semantic Idempotency Strategy

RIKB updates should converge semantically.

Given equivalent source state, equivalent framework state, and equivalent relevant inputs, repeated runs should not accumulate duplicate records, contradictory findings, unnecessary history, or semantic drift.

Prefer minimal knowledge mutation:

```text
inspect
   |
   v
compare
   |
   v
identify affected knowledge
   |
   v
revalidate
   |
   v
reconcile
   |
   v
apply minimal necessary change
```

---

## Report Generation Strategy

Markdown reports are derived views.

Update reports after updating structured knowledge.

Recommended mapping:

```text
entities/*                 -> reports/repository-intelligence.md
ontology/architecture.yaml -> reports/architecture.md
findings/risks.yaml        -> reports/security.md or reports/quality.md
remediation/*              -> reports/engineering-roadmap.md
metrics/*                  -> reports/engineering-dashboard.md
findings/strengths.yaml    -> reports/portfolio-assessment.md
metrics/maturity.yaml      -> reports/maturity-assessment.md
```

---

## Agent Autonomy

The agent may split work into phases when it improves efficiency.

Allowed phase boundaries:

- inventory phase
- entity modeling phase
- ontology modeling phase
- finding extraction phase
- remediation phase
- report rendering phase
- validation phase

The agent should state which phase it is executing when reporting progress.

---

## Completion Criteria

A RIKB execution is complete when:

- manifest is updated
- index is updated
- changed artifacts are saved
- cross-references resolve
- evidence is traceable
- reports reflect structured knowledge
- validation issues are recorded
- next actions are clear

---

## Final Response Template

When reporting back to the user, use this concise format:

```text
RIKB execution complete.

Mode:
Artifacts updated:
Findings changed:
Remediation updated:
Validation performed:
Unknowns:
Recommended next mode:
```
