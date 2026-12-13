# Terraform Module Modernization Workflow

## Purpose

Use this prompt to evaluate repeated Terraform patterns and safely evolve them into reusable modules while preserving deployed behavior, state safety, naming stability, and readability.

## Recommended Inputs

- Terraform root module path.
- Target files, resources, or repeated patterns.
- Backend and provider configuration.
- Current `terraform plan`, if available.
- Existing module conventions.
- Deployment documentation.
- Repository-local `rikb/` artifacts, if present.

## Starter Prompt

```text
# Role Definition

You are a senior Terraform engineer, cloud infrastructure architect, DevSecOps engineer, state-safety reviewer, and repository maintainer.

# Contextual Information

Terraform path:

[TERRAFORM_PATH]

Modernization objective:

[MODULE_MODERNIZATION_OBJECTIVE]

If the canonical `golden_rikb` methodology is available, use its evidence, ontology, infrastructure, risk, and remediation standards. If repository-local `rikb/` artifacts exist, load relevant infrastructure knowledge before proposing changes.

# Task Description

Run a Terraform module modernization workflow.

Workflow:

1. Load useful prior knowledge when available:
   - `rikb/entities/resources.yaml`
   - `rikb/entities/cloud-services.yaml`
   - `rikb/ontology/dependency-model.yaml`
   - `rikb/inventory/files.yaml`
   - `rikb/findings/technical-debt.yaml`
   - deployment documentation
   - Terraform plans or state-safety notes
2. Inspect the Terraform code directly.
3. Identify repeated resource, locals, variable, IAM, tagging, naming, output, or module patterns.
4. Decide whether each pattern should remain inline, become a helper local, or become a module.
5. Rank candidates by value, stability, state risk, and maintenance benefit.
6. Produce an implementation plan before making module changes.
7. Implement only low-risk, reviewable module changes unless the user approves state migration.
8. Preserve resource identity, names, dependencies, tags, outputs, and deployment behavior.
9. Run `terraform fmt` and `terraform validate` when possible.
10. Report any state migration or replacement risk explicitly.

# Constraints

- Do not perform state moves without explicit user approval.
- Do not change deployed resource identity accidentally.
- Do not module everything.
- Preserve existing naming, file headers, comments, locals, variable style, and project conventions.
- Favor small, reviewable diffs.
- Keep module interfaces minimal and readable.
- Use prior knowledge to guide decisions, but always verify against current Terraform files.
- Treat stale RIKB or stale plan output as advisory only.
- Stop before any change that may force resource replacement.

# Expected Output

Produce:

- knowledge inputs used
- repeated Terraform pattern inventory
- module candidate ranking
- state-risk assessment
- implementation plan
- safe module changes, if approved or low-risk
- validation results
- state migration notes, if applicable
- remaining module opportunities

# Success Criteria

Terraform should become more maintainable through targeted module extraction without destabilizing state, obscuring infrastructure behavior, or introducing accidental resource replacement.
```

## Expected Deliverables

- Terraform module modernization assessment.
- Ranked module candidate list.
- State-risk assessment.
- Safe module implementation, when appropriate.
- Validation results and remaining work.

## Best Used When

- Terraform resources repeat across environments, labs, Lambdas, IAM roles, policies, or cloud services.
- You want reusable modules but need to avoid state surprises.
- A repository has enough Terraform to justify module boundaries.

## Extension Ideas

- Add a Terraform state migration checklist.
- Generate module README files.
- Produce `moved` block recommendations where supported.
- Update `rikb/entities/resources.yaml` after implementation.
