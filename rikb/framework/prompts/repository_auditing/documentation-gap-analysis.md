# Documentation Gap Analysis

## Purpose

Use this prompt to identify missing, stale, inconsistent, or unclear documentation that prevents users or maintainers from understanding and operating a repository.

## Recommended Inputs

- Repository root path.
- Existing README files, docs folders, runbooks, architecture notes, ADRs, scripts, and Terraform modules.
- Known audience or deployment model.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a technical documentation architect, developer enablement specialist, and repository maintainer.

# Contextual Information

Analyze documentation for the repository at:

[REPOSITORY_PATH]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence and traceability standards.

# Task Description

Perform a documentation gap analysis.

Assess:

- root README quality
- setup and deployment instructions
- architecture documentation
- operational runbooks
- testing and validation instructions
- troubleshooting guidance
- security and secrets handling guidance
- contribution or maintenance guidance
- links, references, and navigation
- consistency between documentation and actual repository contents

# Constraints

- Do not rewrite documentation unless the user asks for implementation.
- Identify gaps based on repository evidence.
- Avoid generic documentation advice.
- Prioritize gaps that block setup, deployment, maintenance, security, or onboarding.
- If a document exists but appears stale, explain the evidence.

# Expected Output

Produce a Markdown analysis containing:

- Documentation inventory
- Audience assessment
- Critical missing documentation
- Stale or incorrect documentation
- Navigation and link issues
- Recommended documentation backlog
- Suggested README or docs structure
- Evidence references

# Success Criteria

The analysis should make it clear what documentation should be added, updated, removed, or reorganized to make the repository maintainable and usable.
```

## Expected Deliverables

- Documentation gap report.
- Prioritized documentation backlog.
- Link and navigation findings.
- Recommended documentation structure.

## Best Used When

- A repository is hard to onboard into.
- Deployment or testing instructions are unclear.
- Documentation exists but may not match the current code.
- You want to prepare a repository for external review.

## Extension Ideas

- Generate or update the missing README sections.
- Validate all Markdown links.
- Create documentation issues from the backlog.
- Map docs to repository-local `rikb/reports/` artifacts.
