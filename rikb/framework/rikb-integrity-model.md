# RIKB Epistemic Integrity Model

## Purpose

This document hardens Golden RIKB's trust model.

RIKB knowledge is not authoritative merely because RIKB generated or recorded it. RIKB knowledge becomes useful when it is evidence-bearing, provenance-aware, validated, verifiable, temporally bounded, revalidatable, conflict-aware, reconcilable, versioned, historically traceable, and reproducibly maintainable.

This model reinforces existing Golden RIKB mechanisms. It does not replace the evidence contract, confidence contract, status lifecycle, merge strategy, validation mode, stable IDs, snapshots, or RIKB safety model.

## Framework Integrity Analysis

The current Golden RIKB framework already contains several strong integrity mechanisms.

| Concern | Current State | Existing Mechanisms | Hardening Direction |
|---|---|---|---|
| Provenance | Existing but incomplete | Evidence records, source file paths, observed timestamps, snapshots | Formalize claim-to-source-to-evidence lineage. |
| Source attribution | Existing and strong | Evidence contract with file, line, heading, selector | Add source authority and scope semantics. |
| Source authority | Existing but implicit | Ontology trust model, security evidence, documentation analysis | Make authority contextual rather than global. |
| Evidence | Existing and strong | Evidence contract, evidence traceability doctrine, evidence artifacts | Connect evidence to claim state, verification, and revalidation. |
| Validation | Existing and strong | Validation mode, artifact contracts, cross-reference checks | Split validation from verification and make both risk-aware. |
| Verification | Existing but implicit | Tests, validation steps, confidence, security evidence | Define verification strategies and evidence thresholds. |
| Confidence | Existing and strong | Confidence contract with High, Medium, Low, Unknown | Tie confidence to evidence strength and verification depth. |
| Knowledge state | Existing but incomplete | Status lifecycle: active, resolved, superseded, stale, archived, unknown | Add observed, supported, corroborated, verified, conflicting, invalidated, unverifiable semantics. |
| Conflict detection | Existing but implicit | Merge strategy handles new conflicting evidence | Require conflict preservation and reconciliation reasoning. |
| Reconciliation | Existing but incomplete | Merge strategy, stale/superseded status | Classify drift, evolution, conflict, corruption, and interpretation error before mutation. |
| Drift detection | Existing and partial | Change detection strategy, schema drift validation | Connect source changes to affected evidence, claims, and derived knowledge. |
| Temporal validity | Existing but incomplete | observed_at, created_at, last_updated, snapshots, history | Track when claims were observed, verified, superseded, invalidated, or believed current. |
| Revalidation | Existing but implicit | Refresh mode, validation mode, update flow | Make revalidation dependency-aware and triggered by relevant source change. |
| Versioning | Existing and partial | manifest, ontology_version, analysis history, snapshots | Distinguish framework version, ontology version, skill/protocol version, source state, and knowledge state. |
| Historical lineage | Existing but incomplete | snapshots, history, supersedes/replaces relationships | Formalize previous claim to current claim lineage where meaningful. |
| Idempotency | Existing but implicit | stable IDs, incremental enrichment, preserve valid knowledge | Define semantic convergence as the idempotency target. |
| Convergence | Missing explicit term | incremental update and merge behavior | Add convergence invariant for repeated runs against unchanged inputs. |
| Invariants | Existing but fragmented | contracts, validation mode, skill registry rules | Collect integrity invariants for framework and repository RIKBs. |
| Safety | Existing and strong | safety rules, `/safe`, destructive action guardrails | Connect safety to risk-weighted verification thresholds. |
| Risk assessment | Existing and strong | finding impact, risk, remediation risk_of_change, security model | Make risk cross-cutting for trust threshold, verification depth, and mutation safeguards. |
| Self-validation | Existing and partial | validation mode, framework docs, skill registry checks | Add self-integrity checks for Golden RIKB itself. |
| Framework integrity | Existing but implicit | Golden/local boundary, canonical files, core skill registry | Add explicit invariants around Golden authority and repository extension limits. |
| Repository integrity | Existing and strong | local RIKB validation, inventory, evidence, reports | Tie repository integrity to source, evidence, claim, and lineage state. |
| Ontology integrity | Existing but implicit | ontology document, artifact contracts, stable relationships | Ensure new integrity semantics are ontology concepts, not scattered rules. |

## Epistemic Integrity Principle

Knowledge is not truth merely because RIKB contains it.

RIKB should treat knowledge as a stateful claim with provenance, evidence, validation, verification, context, temporal boundaries, and lifecycle state.

```text
Knowledge
    !=
Truth merely because RIKB contains it
```

Preferred model:

```text
Knowledge
    |
    v
Source
    |
    v
Evidence
    |
    v
Validation
    |
    v
Verification
    |
    v
Context
    |
    v
Knowledge State
```

## Seven Integrity Pillars

Use these pillars as Golden RIKB's integrity lens.

| Pillar | Fundamental Question |
|---|---|
| Provenance | Where did this knowledge come from? |
| Trust | Why should this source or assertion be trusted in this context? |
| Validation And Verification | What evidence establishes correctness? |
| Temporal Integrity | Is this still true, and when was it true? |
| Reconciliation | What happens when evidence conflicts or changes? |
| Versioning And Lineage | How and why did this knowledge evolve? |
| Idempotency And Self-Integrity | Can RIKB repeatedly maintain itself without degradation? |

These are dimensions of the framework, not seven separate subsystems.

## Claim Model

Meaningful assertions should be representable as claims when the assertion affects findings, risks, architecture, remediation, maturity, safety, or future automation.

Do not create verbose claim metadata for every trivial observation.

A claim should be able to trace through:

```text
Claim
  |
  +-- derived from -> Source
  +-- observed by -> Analysis / Agent
  +-- supported by -> Evidence
  +-- validated by -> Validation Method
  +-- verified by -> Verification Method, where applicable
  +-- established at -> Time / Version
  +-- associated with -> Knowledge State
```

## Source Authority Model

Source authority is contextual.

Do not use a simplistic global authority hierarchy.

The question is:

> Which source is authoritative for this claim, in this domain, layer, and context?

Examples:

| Source Type | Often Authoritative For | Limits |
|---|---|---|
| Implementation | Actual behavior encoded in source | May be unused, untested, or environment-dependent. |
| Configuration | Runtime options and deployment intent | May be incomplete without environment values. |
| Tests | Verified or expected behavior | May be stale, partial, or not executed. |
| Schemas | Data shape and constraints | May not prove runtime correctness. |
| Documentation | Intended usage and explanation | May be stale or aspirational. |
| Runtime output | Observed behavior | May be environment-specific or transient. |
| Generated artifact | Build output or derived state | May be stale or non-authoritative source. |
| External source | External context or vendor rules | Must be evaluated for recency, scope, and relevance. |

When sources disagree, treat the disagreement as information to investigate.

## Knowledge States

Golden RIKB already uses lifecycle states such as `active`, `resolved`, `superseded`, `stale`, `deprecated`, `archived`, and `unknown`.

This model strengthens state reasoning with these semantic states:

```text
unknown
observed
supported
corroborated
verified
conflicting
stale
superseded
invalidated
unverifiable
```

Use existing statuses when they fit. Use these semantics to clarify trust and lifecycle decisions.

State guidance:

- `unknown`: evidence is unavailable or insufficient.
- `observed`: repository evidence was seen but not deeply validated.
- `supported`: evidence supports the claim.
- `corroborated`: independent evidence sources support the claim.
- `verified`: appropriate verification establishes the claim for its context.
- `conflicting`: evidence sources disagree.
- `stale`: source or evidence changed enough that the claim requires revalidation.
- `superseded`: a newer claim replaces this claim with lineage preserved.
- `invalidated`: evidence shows the claim is no longer correct.
- `unverifiable`: verification is not possible with available evidence.

## Validation Versus Verification

Validation and verification are related but distinct.

Validation asks whether the artifact, structure, reference, or data satisfies expected rules.

Verification asks whether the claim is correct in context.

Verification strategies include:

| Strategy | Question |
|---|---|
| Structural | Does the data satisfy its expected structure? |
| Referential | Do relationships resolve correctly? |
| Semantic | Does the information actually mean what RIKB claims? |
| Cross-source | Do independent sources corroborate the claim? |
| Behavioral | Does implementation behavior match the claim? |
| Runtime | Can the claim be observed during execution? |
| Historical | Is the claim consistent with provenance and lineage? |

Do not apply every strategy to every claim. Choose verification depth based on risk and consequence.

## Risk-Weighted Verification

Verification depth should be proportional to the consequence of being wrong.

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

Guidance:

- Low consequence: basic validation may be enough.
- Moderate consequence: validate plus corroborate with another relevant source.
- High consequence: require multiple evidence paths or explicit uncertainty.
- Destructive or irreversible: require maximum appropriate verification and safeguards.

`/safe` raises verification thresholds and mutation safeguards for compatible skills.

## Temporal Integrity

Repository knowledge is not permanently true merely because it was previously verified.

RIKB should distinguish:

```text
was observed
was supported
was verified
is believed current
is currently verified
may be stale
was superseded
was invalidated
```

Lifecycle:

```text
DISCOVER
   |
   v
OBSERVE
   |
   v
VALIDATE
   |
   v
VERIFY
   |
   v
USE
   |
   v
REVALIDATE
   |
   +----------------+
   |                |
   v                v
UNCHANGED        CHANGED
   |                |
   v                v
retain          reconcile
                    |
                    v
                 lineage
```

The goal is to prevent knowledge fossilization.

## Dependency-Aware Revalidation

RIKB should revalidate affected knowledge rather than regenerate everything.

When a source changes:

```text
Source changed
      |
      v
Which evidence depends on it?
      |
      v
Which claims depend on that evidence?
      |
      v
Which derived knowledge may now be stale?
      |
      v
What actually requires revalidation?
```

Use dependency-aware revalidation when inventory, evidence, claim, and relationship artifacts provide enough information.

Fallback to broader refresh only when dependency analysis is insufficient.

## Difference Classification

When current evidence differs from existing knowledge, classify the difference before mutation.

Possible classifications:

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

The classification determines whether to retain, revalidate, reconcile, supersede, invalidate, or repair knowledge.

## Conflict Reconciliation

Do not silently choose one source when evidence conflicts.

Preferred model:

```text
Source A -> Claim X
Source B -> Claim Y
             |
             v
          Conflict
             |
      evidence analysis
             |
      authority analysis
             |
      temporal analysis
             |
        reconciliation
```

If uncertainty remains, preserve unresolved uncertainty rather than manufacturing certainty.

## Versioning And Lineage

Distinguish framework versioning from repository knowledge state.

Framework layer:

```text
Golden RIKB Framework Version
  |
  +-- ontology version
  +-- protocol version
  +-- skill version
  +-- framework behavior
```

Repository knowledge layer:

```text
Repository Knowledge State
  |
  +-- analysis generation
  +-- source state
  +-- evidence state
  +-- claim state
  +-- knowledge lineage
```

This distinction helps future agents understand whether knowledge changed because:

- the repository changed
- Golden RIKB became better at understanding it
- both changed

Preserve lineage when a change affects meaningful engineering understanding.

Avoid retaining history for meaningless cosmetic churn.

## Semantic Idempotency

RIKB idempotency is semantic convergence, not byte-for-byte identical output.

Given equivalent source state, equivalent framework state, and equivalent relevant inputs, repeated RIKB operations should converge on the same semantic knowledge state without accumulating duplicates, contradictions, unnecessary rewrites, historical noise, or semantic drift.

```text
RIKB(Source X)
      |
      v
Knowledge State A

RIKB(Source X)
      |
      v
Knowledge State A
```

## Minimal Knowledge Mutation

Prefer:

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

over:

```text
delete knowledge
   |
   v
regenerate everything
```

Full regeneration is valid only when the source state, framework change, corruption, or missing lineage justifies it.

## Framework Invariants

Golden RIKB integrity depends on invariants.

Required invariants:

- Every canonical skill has one canonical identity.
- Every alias resolves unambiguously.
- Modifiers do not create duplicate skill families when composition is sufficient.
- Protected Golden semantics cannot be silently redefined by repository extensions.
- Active knowledge cannot simultaneously occupy logically incompatible states.
- Superseded knowledge remains traceable when lineage matters.
- Evidence relationships cannot silently point to nonexistent sources.
- Generated repository knowledge cannot silently overwrite Golden Framework authority.
- Markdown reports cannot become the only source of important structured knowledge.
- Repeated updates against unchanged relevant inputs converge semantically.
- Framework migrations preserve required lineage and semantics.
- Source authority, evidence strength, confidence, and verification remain distinguishable.

## RIKB Self-Integrity

RIKB should reason about its own integrity without becoming recursively noisy.

Self-integrity checks should validate:

- framework file references
- skill registry consistency
- alias uniqueness
- modifier composition semantics
- ontology section continuity
- artifact contract consistency
- required layouts
- Markdown and structured artifact alignment
- evidence, claim, and lineage relationships
- stale or orphaned framework concepts

## `/update` Integrity Lifecycle

The `/update` skill should mature toward this lifecycle:

```text
/update
   |
   v
inspect framework + knowledge state
   |
   v
inspect relevant source state
   |
   v
detect meaningful changes
   |
   v
classify drift / evolution / conflict
   |
   v
identify affected knowledge
   |
   v
validate existing claims
   |
   v
collect new evidence
   |
   v
revalidate affected knowledge
   |
   v
reconcile conflicts
   |
   v
preserve meaningful lineage
   |
   v
apply minimal necessary changes
   |
   v
verify invariants
   |
   v
confirm semantic convergence
```

Do not replace stronger existing update behavior. Enrich it with this lifecycle when it exposes missing context, weak provenance, stale evidence, unresolved conflict, or excessive regeneration.
