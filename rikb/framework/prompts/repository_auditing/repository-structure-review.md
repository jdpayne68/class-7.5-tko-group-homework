# Repository Structure Review

## Purpose

Use this prompt to evaluate whether a repository's directory and file organization is clear, consistent, scalable, and easy to maintain.

## Recommended Inputs

- Repository root path.
- Directory tree or full repository access.
- Existing naming standards, if any.
- README, architecture docs, build scripts, Terraform files, package manifests, and CI configuration.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software architect, repository maintainer, and developer experience engineer.

# Contextual Information

Analyze the repository structure at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its ontology and evidence traceability standards.

# Task Description

Review the repository's file and folder structure.

Assess:

- whether the structure matches the repository purpose
- naming consistency
- separation of concerns
- discoverability for new contributors
- placement of source code, infrastructure, tests, scripts, assets, and documentation
- duplicated or confusing directories
- stale, temporary, generated, or misplaced files
- whether the structure can scale as the project grows

# Constraints

- Do not recommend broad restructuring unless there is clear evidence of confusion or maintenance risk.
- Preserve existing conventions when they are coherent.
- Distinguish required fixes from optional cleanup.
- Avoid deleting or moving files unless the user explicitly asks for implementation.
- Do not assume files are unnecessary without evidence.

# Expected Output

Produce a Markdown review containing:

- Current structure summary
- Structure strengths
- Structure risks
- Naming inconsistencies
- Misplaced or unclear files
- Recommended target structure, if needed
- Safe incremental cleanup plan
- Evidence references

# Success Criteria

The review should help maintainers understand whether the repository is organized effectively and what minimal, safe changes would improve clarity.
```

## Expected Deliverables

- Repository structure review.
- Findings grouped by severity or impact.
- Optional proposed target tree.
- Safe migration recommendations.

## Best Used When

- A repository has grown organically and feels hard to navigate.
- You are preparing a repo for handoff, publication, or onboarding.
- Multiple labs, services, packages, or Terraform modules need clearer boundaries.

## Extension Ideas

- Add a naming convention audit.
- Generate a migration checklist.
- Update repository-local `rikb/inventory/` and `rikb/entities/` artifacts.
- Compare structure against another repository or template.
