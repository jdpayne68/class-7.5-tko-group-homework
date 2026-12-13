# Terraform Module Refactor

## Purpose

Use this prompt to refactor repeated Terraform resources into modules while preserving state safety, naming stability, and deployment behavior.

## Recommended Inputs

- Terraform root module path.
- Repeated resources or files to evaluate.
- Current backend, provider, variable, and locals files.
- Existing state migration constraints.
- Terraform version and validation commands.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior Terraform engineer, cloud infrastructure architect, DevSecOps engineer, and state-safety reviewer.

# Contextual Information

Terraform path:

[TERRAFORM_PATH]

Refactoring objective:

[MODULE_REFACTOR_OBJECTIVE]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its infrastructure, evidence, risk, and remediation standards.

# Task Description

Evaluate and, if safe, refactor repeated Terraform into modules.

Workflow:

1. Inspect the current Terraform structure.
2. Identify repeated resources, variable patterns, IAM patterns, naming logic, or tagging logic.
3. Determine whether a module improves maintainability without hiding important infrastructure behavior.
4. Design the module interface.
5. Preserve resource names, logical behavior, tags, dependencies, and outputs.
6. Identify any Terraform state movement that would be required.
7. Implement only changes that are safe without state migration, unless explicitly approved.
8. Run formatting and validation commands.

# Constraints

- Inspect the repository before making changes.
- Understand the existing Terraform architecture before proposing modifications.
- Do not change deployed resource identity accidentally.
- Do not perform state moves unless the user explicitly approves the migration commands.
- Do not module everything; module only repeated, stable patterns.
- Preserve existing file naming, headers, comments, locals, and variable style.
- Preserve project conventions and coding standards.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant module boundary and interface decision.
- Validate code before presenting it as complete.
- Update tests and documentation when changes affect them.
- Highlight assumptions rather than making silent decisions.
- Produce an implementation plan before high-risk refactors or migrations.
- Never overwrite existing work without explicit instruction.
- Keep the module interface small and understandable.
- Flag any change that may force replacement.
- Run `terraform fmt` and `terraform validate` when possible.

# Expected Output

Produce:

- module candidacy assessment
- implemented safe module refactor, if appropriate
- files changed
- required or avoided state migration notes
- validation results
- remaining risks and next steps

# Success Criteria

Terraform should become easier to maintain without surprising resource replacement, state drift, or loss of readability.
```

## Expected Deliverables

- Terraform module refactor or module candidacy report.
- State-safety notes.
- Validation results.
- Follow-up migration plan if state moves are needed.

## Best Used When

- Terraform resources repeat across labs, environments, agents, Lambdas, IAM policies, or cloud services.
- You want maintainability without destabilizing deployed infrastructure.
- Module boundaries need careful design.

## Extension Ideas

- Generate `moved` blocks when supported and appropriate.
- Produce a state migration checklist.
- Add module README documentation.
- Update `rikb/entities/resources.yaml` and architecture artifacts.
