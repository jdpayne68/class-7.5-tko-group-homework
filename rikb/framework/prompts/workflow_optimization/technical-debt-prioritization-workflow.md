# Technical Debt Prioritization Workflow

## Purpose

Use this prompt to consolidate technical debt signals into a practical, prioritized remediation plan that balances engineering value, risk, effort, and repository maturity.

## Recommended Inputs

- Repository root path.
- Technical debt assessment, if available.
- Code quality audit.
- Architecture review.
- Security findings.
- Test inventory.
- Dependency inventory.
- Repository-local `rikb/` artifacts, if present.

## Starter Prompt

```text
# Role Definition

You are a senior engineering advisor, technical debt analyst, software architect, DevSecOps reviewer, and repository maintainer.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Prioritization objective:

[TECHNICAL_DEBT_OBJECTIVE]

If the canonical `golden_rikb` methodology is available, use its evidence, findings, risks, remediation, maturity, and roadmap standards. If repository-local `rikb/` artifacts exist, load relevant technical debt knowledge before proposing priorities.

# Task Description

Run a technical debt prioritization workflow.

Workflow:

1. Load useful prior knowledge when available:
   - technical debt assessment
   - code quality audit
   - architecture report
   - security findings
   - dependency inventory
   - test inventory
   - maturity scorecard
   - `rikb/findings/technical-debt.yaml`
   - `rikb/findings/risks.yaml`
   - `rikb/remediation/backlog.yaml`
   - `rikb/metrics/maturity.yaml`
2. Inspect relevant repository files directly.
3. Consolidate duplicate or overlapping debt items.
4. Separate actual technical debt from normal unfinished work, intentional lab tradeoffs, and optional polish.
5. Score debt by:
   - operational risk
   - development friction
   - security impact
   - cost of delay
   - remediation effort
   - dependency on other work
6. Group debt into quick wins, near-term fixes, strategic refactors, and deferred items.
7. Produce a prioritized remediation plan.
8. Recommend the smallest valuable next action.
9. Update implementation guidance only if requested.

# Constraints

- Do not overstate debt without evidence.
- Do not treat all gaps as urgent.
- Account for repository type and maturity.
- Preserve intentional design tradeoffs when documented.
- Keep recommendations actionable and sequenced.
- Treat stale reports as advisory and verify against current files.
- Do not implement fixes unless explicitly requested.

# Expected Output

Produce:

- knowledge inputs used
- consolidated technical debt inventory
- prioritization criteria
- ranked debt backlog
- quick wins
- strategic remediation items
- deferred or acceptable debt
- recommended next action
- risks, assumptions, and validation needs

# Success Criteria

The workflow should turn scattered debt observations into a practical remediation plan that helps maintainers decide what to fix first and why.
```

## Expected Deliverables

- Consolidated technical debt inventory.
- Ranked remediation backlog.
- Quick wins and strategic debt items.
- Recommended next action.
- Risk and assumption summary.

## Best Used When

- A repository has many findings and needs prioritization.
- Teams need a maintenance roadmap.
- Technical debt must be balanced against feature delivery.
- Audits need to become actionable engineering work.

## Extension Ideas

- Generate `rikb/remediation/backlog.yaml`.
- Add effort estimates and confidence ratings.
- Produce issue drafts.
- Track debt movement across snapshots.
