# Repository Health Dashboard

## Purpose

Use this prompt to produce a concise, evidence-based health dashboard for a repository. It is designed for quick orientation, triage, and ongoing repository stewardship.

## Recommended Inputs

- Repository root path.
- Existing `README.md`, docs, CI configuration, Terraform, application code, scripts, and tests.
- Existing repository-local `rikb/` directory, if present.
- Any known project goals, production expectations, or maintenance concerns.

## Starter Prompt

```text
# Role Definition

You are a senior repository maintainer, DevSecOps engineer, software quality analyst, and technical documentation advisor.

# Contextual Information

Analyze the repository at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, traceability, stable identifier, and confidence standards.

# Task Description

Create a repository health dashboard that summarizes the current engineering condition of the repository.

Assess:

- repository purpose and clarity
- structure and navigability
- documentation quality
- build and deployment readiness
- testing and validation posture
- security posture
- dependency and tooling health
- maintainability
- operational maturity
- immediate risks and quick wins

# Constraints

- Base every conclusion on repository evidence.
- Do not invent workflows, tooling, or project goals.
- Preserve the repository's existing conventions and terminology.
- Prioritize actionable findings over broad commentary.
- Keep the dashboard concise enough for an engineer to scan quickly.
- If evidence is missing, call it out as an unknown rather than guessing.

# Expected Output

Produce a Markdown dashboard containing:

- Executive snapshot
- Health score summary
- Strengths
- Risks
- Technical debt
- Documentation gaps
- Testing and validation gaps
- Security observations
- Quick wins
- Recommended next actions
- Evidence references

# Success Criteria

The dashboard should help an engineer understand the repository's current condition, identify the most important risks, and decide what to improve next without reading the entire codebase first.
```

## Expected Deliverables

- A Markdown repository health dashboard.
- A prioritized list of findings and next actions.
- Evidence references for major conclusions.
- Optional updates to local `rikb/` artifacts if the user requests persistent knowledge updates.

## Best Used When

- You need a fast but meaningful repository status review.
- A repository is being handed off to another engineer.
- You want a lightweight alternative to a full RIKB analysis.
- You need to decide where to spend maintenance effort first.

## Extension Ideas

- Add scoring weights for security, documentation, testing, and maintainability.
- Generate a machine-readable YAML scorecard.
- Compare current health against a previous dashboard.
- Convert findings into GitHub issues or a remediation backlog.
