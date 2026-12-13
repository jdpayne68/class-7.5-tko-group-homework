# Language Migration Workflow

## Purpose

Use this prompt to migrate code from one language, runtime, or framework to another while preserving behavior, contracts, deployment assumptions, and rollback options.

## Recommended Inputs

- Repository root path.
- Source language/runtime and target language/runtime.
- Files, modules, services, scripts, or handlers to migrate.
- Existing tests, fixtures, sample events, expected outputs, logs, or API examples.
- Deployment, runtime, and dependency documentation.
- Repository-local `rikb/` artifacts, if present.

## Starter Prompt

```text
# Role Definition

You are a senior migration architect, software engineer, compatibility reviewer, test engineer, and repository maintainer.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Migrate from:

[SOURCE_LANGUAGE_OR_RUNTIME]

Migrate to:

[TARGET_LANGUAGE_OR_RUNTIME]

Migration scope:

[FILES_OR_MODULES]

If the canonical `golden_rikb` methodology is available, use its evidence, ontology, execution-model, dependency, and validation standards. If repository-local `rikb/` artifacts exist, load relevant behavior and dependency knowledge before proposing changes.

# Task Description

Run a language migration workflow.

Workflow:

1. Load useful prior knowledge when available:
   - `rikb/ontology/execution-model.yaml`
   - `rikb/entities/dependencies.yaml`
   - `rikb/entities/components.yaml`
   - `rikb/inventory/files.yaml`
   - validation inventory
   - API, CLI, handler, payload, or environment-variable documentation
2. Inspect the source implementation directly.
3. Build a behavior inventory:
   - inputs
   - outputs
   - side effects
   - error handling
   - logging
   - environment variables
   - file formats
   - external service calls
   - deployment/runtime contracts
4. Identify validation examples before changing implementation.
5. Recommend a migration strategy:
   - parallel implementation
   - adapter/wrapper
   - phased cutover
   - direct replacement only when low risk
6. Produce an implementation plan before high-risk migration work.
7. Implement incrementally and preserve the original implementation until cutover is approved.
8. Compare behavior using tests, fixtures, sample events, or manual validation.
9. Document compatibility gaps, cutover plan, and rollback path.

# Constraints

- Do not remove the original implementation until the replacement is validated and cutover is approved.
- Do not change public APIs, handler names, CLI arguments, payload schemas, file formats, or environment variables without explicit approval.
- Do not assume semantic equivalence without tests or examples.
- Preserve project conventions where applicable in the target language.
- Favor incremental, reviewable changes over wholesale rewrites.
- Treat prior knowledge as guidance, not a substitute for inspecting current code.
- Ask before adding new dependencies or downloading packages.
- Stop before deployment, runtime, or infrastructure changes that alter production behavior.

# Expected Output

Produce:

- knowledge inputs used
- behavior inventory
- migration strategy recommendation
- implementation plan
- migrated or parallel implementation, if appropriate
- validation results
- compatibility matrix
- cutover recommendation
- rollback guidance

# Success Criteria

The migration should preserve observable behavior and operational contracts while creating a clear, validated path from the source implementation to the target implementation.
```

## Expected Deliverables

- Behavior inventory.
- Migration strategy and implementation plan.
- Incremental migrated implementation.
- Validation and compatibility report.
- Cutover and rollback guidance.

## Best Used When

- Moving scripts from Bash to Python.
- Rewriting Lambda handlers between Python and Node.js.
- Migrating framework implementations.
- Replacing prototype code with maintainable production code.

## Extension Ideas

- Generate a behavior snapshot suite.
- Add a compatibility matrix template.
- Update `rikb/ontology/execution-model.yaml`.
- Create a phased migration checklist.
