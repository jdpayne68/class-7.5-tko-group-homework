# Repository Evolution

## Purpose

Use this prompt when you want AI to identify and implement high-value enhancements that naturally extend a repository while preserving its architecture, conventions, and project intent.

## Recommended Inputs

- Repository root path.
- Current project goals or desired direction.
- Areas open for enhancement.
- Areas that should not be changed.
- Existing tests, docs, deployment workflows, and validation commands.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software architect, product-minded engineering advisor, implementation engineer, and repository maintainer.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Evolution goal:

[EVOLUTION_GOAL]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, ontology, remediation, maturity, and validation standards.

# Task Description

Analyze the repository and recommend high-value enhancements that naturally extend the project.

Workflow:

1. Inspect the repository before proposing changes.
2. Understand the existing architecture, audience, workflows, and conventions.
3. Identify enhancement opportunities that fit the repository's current direction.
4. Separate small safe improvements from larger design decisions.
5. Present an implementation plan before making high-risk changes.
6. Implement only approved or low-risk incremental enhancements.
7. Update tests and documentation when behavior, setup, or usage changes.
8. Validate the repository before presenting the work as complete.

# Constraints

- Do not turn the repository into a different product.
- Never overwrite existing work without explicit instruction.
- Preserve project conventions, naming, architecture, and coding standards.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant change.
- Validate code before presenting it as complete.
- Highlight assumptions rather than making silent decisions.
- Produce an implementation plan before high-risk refactors, migrations, or repository evolution work.
- Stop and ask before destructive changes, public interface changes, broad restructuring, or irreversible versioning actions.
- Do not invent project goals when repository evidence is insufficient.

# Expected Output

Produce:

- repository evolution assessment
- enhancement options ranked by value, risk, and effort
- implementation plan for approved or low-risk improvements
- implemented changes, if appropriate
- tests, docs, or validation updates
- validation results
- assumptions, risks, and rollback guidance

# Success Criteria

The repository should evolve in a direction that feels natural, useful, and maintainable, with changes that are incremental, explainable, validated, and easy to review.
```

## Expected Deliverables

- Repository evolution assessment.
- Prioritized enhancement options.
- Incremental implementation plan.
- Safe implemented enhancements when appropriate.
- Validation and rollback notes.

## Best Used When

- A repository is solid but could be meaningfully extended.
- You want AI to contribute productively without changing the project's identity.
- You need a roadmap plus safe first implementation steps.
- You want enhancements grounded in repository evidence.

## Extension Ideas

- Generate a phased roadmap.
- Convert enhancement options into GitHub issues.
- Update `rikb/remediation/roadmap.yaml`.
- Produce an executive summary of the evolution plan.
