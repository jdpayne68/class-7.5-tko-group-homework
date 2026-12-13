# Language Migration Refactor

## Purpose

Use this prompt to safely translate or migrate code from one programming language to another while preserving behavior and operational contracts.

## Recommended Inputs

- Repository root path.
- Source language and target language.
- Files or modules to migrate.
- Existing tests, sample inputs, expected outputs, API contracts, or runtime constraints.
- Migration strategy preference: parallel implementation, replacement, or phased cutover.
- Existing repository-local `rikb/` directory, if present.

## Starter Prompt

```text
# Role Definition

You are a senior software engineer, migration architect, test engineer, and compatibility reviewer.

# Contextual Information

Repository:

[REPOSITORY_PATH]

Migrate from:

[SOURCE_LANGUAGE]

Migrate to:

[TARGET_LANGUAGE]

Migration scope:

[FILES_OR_MODULES]

If a repository-local `rikb/` directory exists, use it as supporting context. If the canonical `golden_rikb` methodology is available, follow its evidence, dependency, execution-model, and validation standards.

# Task Description

Plan and perform a safe language migration.

Workflow:

1. Identify current behavior, inputs, outputs, side effects, dependencies, and runtime assumptions.
2. Capture or create validation examples before changing implementation.
3. Choose a safe migration strategy.
4. Prefer parallel implementation when direct replacement is risky.
5. Preserve external contracts, filenames, handlers, CLI arguments, environment variables, and data formats unless explicitly approved.
6. Implement the migrated version.
7. Run behavior comparisons and available tests.
8. Document compatibility gaps and cutover steps.

# Constraints

- Inspect the repository before making changes.
- Understand the existing architecture before proposing modifications.
- Do not remove the original implementation until the replacement is validated and the user approves cutover.
- Do not change public APIs or infrastructure handlers without explicit approval.
- Do not assume semantic equivalence without tests or examples.
- Preserve project conventions and coding standards where they remain relevant in the target language.
- Favor incremental, reviewable changes over sweeping rewrites.
- Maintain backwards compatibility unless explicitly instructed otherwise.
- Explain the rationale behind every significant migration decision.
- Validate code before presenting it as complete.
- Update tests and documentation when changes affect them.
- Highlight assumptions rather than making silent decisions.
- Produce an implementation plan before high-risk refactors or migrations.
- Never overwrite existing work without explicit instruction.
- Preserve operational logging, error handling, and configuration behavior.
- If dependency installation is required, ask before adding or downloading dependencies.

# Expected Output

Produce:

- migration plan
- behavior inventory
- migrated implementation
- comparison tests or validation examples
- compatibility notes
- cutover recommendation
- rollback guidance

# Success Criteria

The target-language implementation should match the source behavior closely enough to validate safely, with a clear path to cut over or roll back.
```

## Expected Deliverables

- Migration plan.
- Translated or parallel implementation.
- Validation examples or tests.
- Cutover and rollback guidance.

## Best Used When

- Moving scripts from Bash to Python.
- Rewriting Node.js Lambdas in Python or Python Lambdas in Node.js.
- Translating prototype code into a preferred production language.
- Migrating tooling while preserving CLI or API behavior.

## Extension Ideas

- Require snapshot tests before migration.
- Generate a compatibility matrix.
- Add phased deployment steps.
- Update documentation and `rikb/ontology/execution-model.yaml`.
