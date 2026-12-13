# Repository Evolution Planning Workflow

## Purpose

Use this prompt to identify, prioritize, and optionally begin high-value repository enhancements that align with the repository's purpose, architecture, maturity, and long-term direction.

## Recommended Inputs

- Repository root path.
- Desired direction or evolution goal.
- Existing roadmap, issues, or backlog.
- Repository health dashboard.
- Maturity scorecard.
- Architecture report.
- Technical debt report.
- Repository-local `rikb/` artifacts, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software architect, engineering strategy advisor, product-minded implementer, repository maintainer, and technical roadmap planner.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Evolution goal:

[EVOLUTION_GOAL]

If the canonical `golden_rikb` methodology is available, use its evidence, ontology, maturity, remediation, and roadmap standards. If repository-local `rikb/` artifacts exist, load relevant repository intelligence before proposing enhancements.

# Task Description

Run a repository evolution planning workflow.

Workflow:

1. Load useful prior knowledge when available:
   - repository health dashboard
   - maturity scorecard
   - architecture report
   - technical debt assessment
   - documentation gap analysis
   - opportunities list
   - remediation roadmap
   - portfolio assessment
   - `rikb/remediation/roadmap.yaml`
   - `rikb/findings/opportunities.yaml`
   - `rikb/metrics/maturity.yaml`
2. Inspect the repository directly.
3. Identify the repository's current purpose, audience, maturity, and architecture boundaries.
4. Identify enhancement opportunities that naturally extend the project.
5. Reject ideas that would turn the repository into a different product.
6. Rank opportunities by engineering value, risk, effort, maturity impact, and architectural fit.
7. Recommend a small next step.
8. Produce an implementation plan before high-risk changes.
9. Implement only approved or clearly low-risk enhancements.
10. Update docs, tests, roadmap, or RIKB artifacts when appropriate.

# Constraints

- Do not invent product goals without evidence.
- Do not overwrite existing work without explicit instruction.
- Preserve project conventions, architecture, naming, and coding standards.
- Favor incremental, reviewable changes over sweeping redesign.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Treat prior knowledge as guidance and verify against current repository files.
- Keep implementation optional unless the user explicitly asks for changes.
- Stop before destructive changes, public interface changes, broad restructuring, or irreversible versioning actions.

# Expected Output

Produce:

- knowledge inputs used
- repository direction assessment
- enhancement opportunity list
- ranked evolution options
- recommended next step
- implementation plan, if action is requested
- safe implemented enhancement, if appropriate
- validation results
- risks, assumptions, and rollback guidance

# Success Criteria

The workflow should identify realistic repository evolution opportunities and help the maintainer move forward without product drift, overengineering, or risky broad rewrites.
```

## Expected Deliverables

- Repository evolution assessment.
- Ranked enhancement options.
- Recommended next step.
- Optional implementation plan.
- Validation and risk summary.

## Best Used When

- A repository is stable and ready to grow.
- You need a roadmap grounded in evidence.
- You want useful enhancements without changing project identity.
- Prior audits need to become a practical evolution plan.

## Extension Ideas

- Generate a phased roadmap.
- Update `rikb/remediation/roadmap.yaml`.
- Produce GitHub issue drafts.
- Create a portfolio-facing evolution summary.
