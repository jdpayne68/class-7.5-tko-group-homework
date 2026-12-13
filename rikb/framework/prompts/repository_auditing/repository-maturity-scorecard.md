# Repository Maturity Scorecard

## Purpose

Use this prompt to score repository maturity across engineering, security, documentation, testing, automation, and operational dimensions.

## Recommended Inputs

- Repository root path.
- Existing docs, source code, tests, CI/CD files, Terraform, scripts, dependency files, and deployment instructions.
- Intended maturity target, if known.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior engineering maturity assessor, DevSecOps advisor, repository maintainer, and technical documentation specialist.

# Contextual Information

Create a maturity scorecard for the repository at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its maturity, scorecard, evidence, and confidence standards.

# Task Description

Assess repository maturity across these dimensions:

- purpose and scope clarity
- structure and maintainability
- documentation
- build and deployment
- testing and validation
- security and secrets handling
- infrastructure quality
- automation and CI/CD
- observability and operations
- contribution readiness
- portfolio or production readiness

# Constraints

- Score only what can be supported by repository evidence.
- Explain every low or high score with specific observations.
- Do not penalize lab or prototype repositories for missing production-only controls unless the repository claims production readiness.
- Keep recommendations practical and sequenced.
- Avoid false precision; use score ranges when evidence is incomplete.

# Expected Output

Produce a Markdown scorecard containing:

- Overall maturity rating
- Dimension scores
- Evidence for each score
- Strengths
- Gaps
- Recommended maturity target
- Phased improvement plan
- Confidence level

# Success Criteria

The scorecard should help maintainers understand the repository's maturity today, what maturity level is realistic next, and which improvements matter most.
```

## Expected Deliverables

- Repository maturity scorecard.
- Dimension-level scoring.
- Evidence-backed maturity assessment.
- Improvement roadmap.

## Best Used When

- Evaluating a repository for readiness.
- Comparing multiple repositories.
- Preparing for portfolio review, internal review, or handoff.
- Tracking repository improvement over time.

## Extension Ideas

- Generate `rikb/metrics/maturity.yaml`.
- Compare maturity against previous snapshots.
- Add weighted scoring based on repository type.
- Create an executive summary from the scorecard.
