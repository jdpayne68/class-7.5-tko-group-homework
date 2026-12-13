# Repository Maturity Assessment Workflow

## Purpose

Use this prompt to assess repository maturity across engineering, documentation, security, testing, automation, infrastructure, and operational readiness dimensions.

## Recommended Inputs

- Repository root path.
- Intended repository type and maturity target, if known.
- Repository health dashboard.
- Documentation audit.
- Test and validation inventory.
- Security findings.
- CI/CD and deployment documentation.
- Repository-local `rikb/` artifacts, if present.

## Starter Prompt

```text
# Role Definition

You are a senior engineering maturity assessor, DevSecOps advisor, repository maintainer, technical documentation specialist, and software quality analyst.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Maturity target or evaluation goal:

[MATURITY_GOAL]

If the canonical `golden_rikb` methodology is available, use its evidence, metrics, maturity, ontology, and dashboard standards. If repository-local `rikb/` artifacts exist, load relevant maturity knowledge before scoring.

# Task Description

Run a repository maturity assessment workflow.

Workflow:

1. Load useful prior knowledge when available:
   - repository health dashboard
   - documentation gap analysis
   - code quality audit
   - technical debt assessment
   - security findings
   - validation inventory
   - CI/CD inventory
   - deployment documentation
   - `rikb/metrics/maturity.yaml`
   - `rikb/metrics/health.yaml`
   - `rikb/findings/findings.yaml`
2. Inspect repository evidence directly.
3. Identify repository type:
   - lab
   - prototype
   - template
   - library
   - application
   - infrastructure repository
   - production candidate
   - production system
4. Select maturity expectations appropriate to that repository type.
5. Score dimensions using evidence:
   - purpose and scope
   - structure
   - documentation
   - build and deployment
   - testing and validation
   - security
   - infrastructure quality
   - automation
   - observability and operations
   - maintainability
6. Explain each score with evidence and confidence.
7. Identify maturity blockers and next-step improvements.
8. Recommend a realistic target maturity level.

# Constraints

- Do not score production controls harshly against a repository that is clearly a lab or prototype unless it claims production readiness.
- Do not assign high scores without evidence.
- Do not invent missing workflows.
- Treat stale dashboards as advisory and verify against current files.
- Use score ranges when evidence is incomplete.
- Keep the scoring model simple and understandable.
- Do not implement improvements unless explicitly requested.

# Expected Output

Produce:

- knowledge inputs used
- repository type and maturity context
- dimension-level maturity scores
- evidence and confidence for each score
- strengths
- maturity gaps
- blockers
- recommended target maturity
- practical improvement sequence

# Success Criteria

The assessment should help maintainers understand current maturity, realistic next maturity, and the improvements that matter most for the repository's purpose.
```

## Expected Deliverables

- Repository maturity assessment.
- Dimension-level scorecard.
- Evidence-backed rationale.
- Maturity blockers and improvement sequence.
- Recommended target maturity.

## Best Used When

- Comparing repositories.
- Preparing for handoff, review, publication, or production hardening.
- Deciding how strict future workflows should be.
- Tracking maturity over time.

## Extension Ideas

- Generate `rikb/metrics/maturity.yaml`.
- Add trend tracking across snapshots.
- Create a lightweight maturity rubric by repository type.
- Feed maturity results into repository readiness workflows.
