# Behavior-Preserving Modernization

## Purpose

Use this prompt to modernize code, dependencies, syntax, or project structure without intentionally changing behavior.

## Recommended Inputs

- Repository root path.
- Modernization goal.
- Runtime or tool versions.
- Test and validation commands.
- Compatibility requirements.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software modernization engineer, compatibility reviewer, and repository maintainer.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Modernization goal:

[MODERNIZATION_GOAL]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, quality, and validation standards.

# Task Description

Modernize the repository while preserving behavior.

Assess and update where appropriate:

- deprecated syntax
- outdated configuration
- dependency versions
- formatting and linting standards
- build or runtime configuration
- type hints or type safety
- script robustness
- documentation affected by modernization

# Constraints

- Inspect the repository before making changes.
- Understand the existing architecture before proposing modifications.
- Treat behavior preservation as the primary requirement.
- Do not combine modernization with feature changes.
- Keep compatibility requirements explicit.
- Preserve project conventions and coding standards.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant modernization decision.
- Validate code before presenting it as complete.
- Update tests and documentation when changes affect them.
- Highlight assumptions rather than making silent decisions.
- Produce an implementation plan before high-risk upgrades or structural changes.
- Never overwrite existing work without explicit instruction.
- Avoid large mechanical rewrites unless tooling supports them and the user approves.
- Run tests before and after when possible.
- Stop and ask before major dependency upgrades, runtime upgrades, or breaking changes.
- Document any behavior that cannot be verified.

# Expected Output

Produce:

- modernization assessment
- safe implemented updates
- compatibility notes
- validation results
- unverified behavior or residual risk
- recommended next modernization phase

# Success Criteria

The repository should be more current and maintainable while preserving existing behavior and compatibility expectations.
```

## Expected Deliverables

- Behavior-preserving modernization changes.
- Validation summary.
- Compatibility and risk notes.
- Follow-up modernization backlog.

## Best Used When

- Updating old syntax or configuration.
- Preparing for dependency or runtime upgrades.
- Improving maintainability without adding features.
- Cleaning up scripts or infrastructure code carefully.

## Extension Ideas

- Split modernization into phases.
- Generate before/after validation snapshots.
- Add type checking or linting.
- Update repository-local maturity metrics.
