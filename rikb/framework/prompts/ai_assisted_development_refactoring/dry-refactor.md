# DRY Refactor

## Purpose

Use this prompt to reduce meaningful duplication while preserving behavior, readability, and local conventions.

## Recommended Inputs

- Repository root path.
- Files, modules, or directories suspected of duplication.
- Test commands or validation workflow.
- Refactoring boundaries or areas to avoid.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software engineer, refactoring specialist, code reviewer, and maintainability advisor.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Refactoring scope:

[FILES_OR_DIRECTORIES]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, technical debt, and validation standards.

# Task Description

Refactor duplicated code to be more DRY where it improves maintainability.

Workflow:

1. Identify repeated logic, repeated data structures, repeated configuration, or repeated formatting.
2. Separate harmful duplication from acceptable local clarity.
3. Choose the smallest abstraction that reduces real maintenance cost.
4. Preserve behavior and public interfaces.
5. Update call sites incrementally.
6. Run focused validation after changes.
7. Document tradeoffs and remaining duplication.

# Constraints

- Inspect the repository before making changes.
- Understand the existing architecture before proposing modifications.
- Do not abstract solely because text looks similar.
- Do not create clever abstractions that make code harder to understand.
- Preserve project conventions, coding standards, local style, and naming.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant refactoring decision.
- Validate code before presenting it as complete.
- Update tests and documentation when changes affect them.
- Highlight assumptions rather than making silent decisions.
- Produce an implementation plan before high-risk refactors or migrations.
- Never overwrite existing work without explicit instruction.
- Keep the refactor behavior-preserving unless explicitly asked otherwise.
- Stop and ask before changing public APIs, data formats, or infrastructure interfaces.
- If tests are weak or absent, describe residual risk clearly.

# Expected Output

Produce:

- duplication findings
- implemented DRY refactor
- explanation of the abstraction chosen
- validation results
- remaining acceptable duplication
- risks and follow-up recommendations

# Success Criteria

The code should be easier to maintain, less repetitive in meaningful ways, and behaviorally equivalent after validation.
```

## Expected Deliverables

- Behavior-preserving DRY refactor.
- Explanation of duplicated patterns removed.
- Validation results.
- Residual-risk summary.

## Best Used When

- Repeated functions, scripts, Terraform blocks, components, or configuration are becoming hard to maintain.
- You want cleaner reuse without a broad redesign.
- Reviewers need a small, readable refactor.

## Extension Ideas

- Add a duplication inventory before implementation.
- Generate tests before refactoring.
- Update repository-local `rikb/findings/technical-debt.yaml`.
- Compare before and after complexity.
