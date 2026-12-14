# RIKB agent integration

Use `.agents/skills/rikb-*/SKILL.md` for RIKB workflows and
`rikb/framework/skills/core-skills.yaml` for canonical aliases and routing.
Native Codex invocation uses `$rikb-health`, `$rikb-update`, `$rikb-query`, etc.
Natural requests such as "check RIKB health" can select the matching skill.
Use `$rikb-compare` to compare behavior across named targets and `$rikb-impact`
to trace the consumers of a proposed change. For the path of one request or event,
use `$rikb-query` and ask it to trace the flow.
Slash aliases are RIKB text conventions, not native command registration.
For ordinary repository questions, retrieve selectively from `rikb/index.yaml`
and `rikb/retrieval-policy.yaml`, then verify relevant source. Read-only questions
and health checks do not mutate knowledge. Requested knowledge updates preserve
IDs, evidence and snapshots and synchronize owning artifacts, index and manifest.
Read `rikb/framework/rikb-codex-skills.md` for tool commands and installation limits.
The framework is methodology; project facts belong in `rikb/` outside `framework/`.
Use $vault-sanitize before writing potentially sensitive evidence and $vault-review for human review.
Always exclude rikb/vault from normal retrieval, indexing, snapshots, and generated reports.
For Terraform style tasks, follow the extension registry linked from the core registry.
Use local instructions and applicable approved guidance for routine work. Load the
style-discovery skill only for explicit discovery or refresh.
For an operator runbook, follow the repository-make-runbook workflow and skill
listed in the same extension registry.
