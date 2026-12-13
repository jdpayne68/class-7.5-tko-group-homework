# AI-Assisted Development And Refactoring

This prompt library focuses on safe AI-assisted implementation work.

Use these prompts when the AI should create, modify, complete, modernize, refactor, or evolve a repository while preserving project quality and minimizing risk.

## Prompts

- [Finish Repository Safely](finish-repository-safely.md)
- [Add Or Edit Feature Safely](add-or-edit-feature-safely.md)
- [DRY Refactor](dry-refactor.md)
- [Terraform Module Refactor](terraform-module-refactor.md)
- [Language Migration Refactor](language-migration-refactor.md)
- [Behavior-Preserving Modernization](behavior-preserving-modernization.md)
- [Repository Evolution](repository-evolution.md)

## Shared Guardrails

Every prompt in this category should instruct the AI to:

- inspect the repository before making changes
- understand the existing architecture before proposing modifications
- preserve project conventions and coding standards
- favor incremental, reviewable changes over sweeping rewrites
- maintain backwards compatibility unless explicitly instructed otherwise
- explain the rationale behind every significant change
- validate code before presenting it as complete
- update tests and documentation when behavior changes
- highlight assumptions rather than making silent decisions
- produce implementation plans before high-risk refactors or migrations
- never overwrite existing work without explicit instruction
