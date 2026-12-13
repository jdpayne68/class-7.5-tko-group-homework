# Code Quality Audit

## Purpose

Use this prompt to evaluate code quality, maintainability, readability, consistency, and implementation risk across a repository.

## Recommended Inputs

- Repository root path.
- Source code, scripts, infrastructure code, tests, package manifests, and linting configuration.
- Existing style guides or contribution standards.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software engineer, code reviewer, quality analyst, and maintainability advisor.

# Contextual Information

Analyze code quality for the repository at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, confidence, and finding classification standards.

# Task Description

Perform a code quality audit.

Assess:

- readability and naming
- modularity and separation of concerns
- duplication
- error handling
- configuration handling
- logging and observability
- dependency usage
- testability
- consistency with local patterns
- complexity hotspots
- fragile or risky implementation patterns

# Constraints

- Prioritize bugs, maintainability risks, and operational impact.
- Do not recommend stylistic changes unless they improve clarity or reduce risk.
- Preserve existing project conventions.
- Avoid broad rewrites unless there is strong evidence.
- Use file and line references where possible.
- If tests or tooling are unavailable, state that limitation.

# Expected Output

Produce a Markdown audit containing:

- Summary assessment
- High-impact findings
- Maintainability risks
- Complexity hotspots
- Testability gaps
- Positive patterns worth preserving
- Recommended remediation steps
- Evidence references

# Success Criteria

The audit should help maintainers identify the code quality issues most likely to cause defects, slow development, or make the repository harder to operate.
```

## Expected Deliverables

- Code quality audit.
- Prioritized findings.
- Evidence-backed remediation recommendations.
- Optional follow-up implementation plan.

## Best Used When

- Preparing for refactoring.
- Reviewing inherited code.
- Auditing scripts, Lambdas, Terraform, or application code.
- Deciding whether a repository is ready for broader use.

## Extension Ideas

- Generate targeted refactoring patches.
- Add linting or formatting recommendations.
- Produce a technical debt backlog.
- Update repository-local `rikb/findings/technical-debt.yaml`.
