# Technical Debt Assessment

## Purpose

Use this prompt to identify, classify, and prioritize technical debt so maintainers can plan remediation without losing sight of delivery priorities.

## Recommended Inputs

- Repository root path.
- Source code, Terraform, scripts, tests, documentation, CI configuration, and dependency manifests.
- Known deadlines, operational constraints, or current pain points.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior engineering advisor, technical debt analyst, software architect, and repository maintainer.

# Contextual Information

Assess technical debt for the repository at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, risk, remediation, and maturity progression standards.

# Task Description

Identify and prioritize technical debt across the repository.

Assess debt related to:

- architecture
- code quality
- testing
- documentation
- security
- dependency management
- infrastructure
- configuration
- automation
- operational readiness
- repository organization

# Constraints

- Distinguish technical debt from ordinary unfinished work.
- Tie each debt item to evidence and operational impact.
- Avoid vague recommendations such as "clean up code."
- Prioritize debt by risk, cost of delay, and remediation effort.
- Preserve intentional lab, demo, or prototype tradeoffs when documented.

# Expected Output

Produce a Markdown assessment containing:

- Debt summary
- Debt inventory
- Severity and effort ratings
- Cost of delay
- Quick wins
- Larger remediation items
- Deferred or acceptable debt
- Suggested remediation roadmap
- Evidence references

# Success Criteria

The assessment should turn vague maintenance concerns into a concrete, prioritized technical debt backlog.
```

## Expected Deliverables

- Technical debt assessment.
- Prioritized debt backlog.
- Quick wins and phased remediation plan.
- Evidence references.

## Best Used When

- Planning maintenance work.
- Preparing a repository for production hardening.
- Deciding what to fix before adding features.
- Creating a roadmap from scattered code review concerns.

## Extension Ideas

- Convert debt items into issue templates.
- Generate `rikb/remediation/backlog.yaml`.
- Add effort estimates and owner recommendations.
- Compare debt changes across repository snapshots.
