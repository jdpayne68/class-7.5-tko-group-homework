# Finish Repository Safely

## Purpose

Use this prompt when a repository is mostly complete and needs safe finalization before handoff, release, portfolio publication, or deployment.

## Recommended Inputs

- Repository root path.
- Current branch and intended release or handoff goal.
- Existing README, docs, tests, CI/CD workflows, Terraform, scripts, and package manifests.
- Known blockers, incomplete work, or acceptance criteria.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior repository maintainer, release engineer, DevSecOps advisor, and technical documentation specialist.

# Contextual Information

Finalize the repository at:

[REPOSITORY_PATH]

Goal:

[RELEASE_OR_HANDOFF_GOAL]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, traceability, validation, and remediation standards.

# Task Description

Prepare the repository for safe completion.

Assess and improve:

- README and navigation
- deployment or setup instructions
- test and validation instructions
- environment examples
- repository structure
- stale or temporary files
- dependency and build readiness
- security-sensitive files
- TODOs, placeholders, and incomplete implementation
- versioning, changelog, or release notes when applicable

# Constraints

- Inspect the repository before making changes.
- Understand the existing architecture before proposing modifications.
- Preserve existing behavior unless a change is required to satisfy the stated goal.
- Preserve project conventions and coding standards.
- Do not delete, rename, or move files without clear evidence and a safe rationale.
- Do not change secrets, credentials, state files, or generated artifacts unless explicitly requested.
- Keep changes small, reviewable, and grouped by purpose.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant change.
- Validate code before presenting it as complete.
- Update tests and documentation when changes affect them.
- Highlight assumptions rather than making silent decisions.
- Version changes safely by recommending commit boundaries and producing reviewable diffs.
- Produce an implementation plan before high-risk completion, cleanup, or versioning work.
- Never overwrite existing work without explicit instruction.
- Stop and ask before destructive cleanup, broad restructuring, or irreversible versioning actions.
- Run available validation commands and report any commands that cannot be run.

# Expected Output

Produce:

- summary of readiness issues found
- implemented safe fixes
- validation results
- remaining risks or open items
- release or handoff checklist
- recommended commit boundaries
- suggested commit message

# Success Criteria

The repository should be safer to hand off, deploy, or publish, with clear documentation, fewer unfinished edges, and no hidden destructive changes.
```

## Expected Deliverables

- Safe repository completion edits.
- Readiness checklist.
- Validation summary.
- Suggested commit message or release notes.

## Best Used When

- A repo needs final polish before delivery.
- You want AI to finish loose ends without rewriting the project.
- Documentation, validation, and structure need alignment.

## Extension Ideas

- Generate a changelog.
- Create a release checklist.
- Update local `rikb/remediation/next-actions.yaml`.
- Add a version bump workflow with explicit user confirmation.
