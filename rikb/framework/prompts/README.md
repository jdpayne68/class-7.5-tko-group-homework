# RIKB Prompt Library

This directory contains reusable prompts for invoking and extending the canonical `golden_rikb` methodology.

Prompts are workflow assets.

Skills are the command-facing layer that resolves user intent into these prompts, protocols, and workflows.

For slash command behavior, see:

- [RIKB Skill-First Command Interface](../rikb-skill-interface.md)
- [Golden RIKB Core Skills](../skills/README.md)

For epistemic integrity, evidence lifecycle, provenance, verification, reconciliation, and update hardening, see:

- [RIKB Epistemic Integrity Model](../rikb-integrity-model.md)

For repository-local context loading, use task-proportional retrieval from:

- [RIKB Retrieval Policy](../retrieval-policy.yaml)

## Quick Start

- [RIKB Quick Start](rikb-quick-start.md): immediate single-repository and multi-repository RIKB analysis prompts.

## Prompt Categories

Future category folders should live beside the quick-start file.

Recommended categories:

- [Repository Auditing](repository_auditing/): repository health, structure, documentation, quality, debt, and maturity workflows.
- `security_auditing/`
- `architecture_review/`
- `code_generation/`
- [AI-Assisted Development And Refactoring](ai_assisted_development_refactoring/): guarded implementation, completion, modernization, refactoring, Terraform module, language migration, and repository evolution workflows.
- `repository_maintenance/`
- `documentation/`
- `testing_validation/`
- [Workflow Optimization](workflow_optimization/): workflow opportunity assessment, deployed workflow prompts, and reusable workflow primitive discovery.
- `insight_reporting/`

## Available Repository Auditing Prompts

- [Repository Health Dashboard](repository_auditing/repository-health-dashboard.md)
- [Repository Structure Review](repository_auditing/repository-structure-review.md)
- [Documentation Gap Analysis](repository_auditing/documentation-gap-analysis.md)
- [Code Quality Audit](repository_auditing/code-quality-audit.md)
- [Technical Debt Assessment](repository_auditing/technical-debt-assessment.md)
- [Repository Maturity Scorecard](repository_auditing/repository-maturity-scorecard.md)

## Available AI-Assisted Development And Refactoring Prompts

- [Finish Repository Safely](ai_assisted_development_refactoring/finish-repository-safely.md)
- [Add Or Edit Feature Safely](ai_assisted_development_refactoring/add-or-edit-feature-safely.md)
- [DRY Refactor](ai_assisted_development_refactoring/dry-refactor.md)
- [Terraform Module Refactor](ai_assisted_development_refactoring/terraform-module-refactor.md)
- [Language Migration Refactor](ai_assisted_development_refactoring/language-migration-refactor.md)
- [Behavior-Preserving Modernization](ai_assisted_development_refactoring/behavior-preserving-modernization.md)
- [Repository Evolution](ai_assisted_development_refactoring/repository-evolution.md)

## Available Workflow Optimization Prompts

- [Workflow Opportunity Assessment](workflow_optimization/workflow-opportunity-assessment.md)
- [Terraform Module Modernization Workflow](workflow_optimization/terraform-module-modernization-workflow.md)
- [Language Migration Workflow](workflow_optimization/language-migration-workflow.md)
- [Repository Readiness Workflow](workflow_optimization/repository-readiness-workflow.md)
- [Knowledge-Aware Refactoring Workflow](workflow_optimization/knowledge-aware-refactoring-workflow.md)
- [Repository Evolution Planning Workflow](workflow_optimization/repository-evolution-planning-workflow.md)
- [Technical Debt Prioritization Workflow](workflow_optimization/technical-debt-prioritization-workflow.md)
- [Repository Maturity Assessment Workflow](workflow_optimization/repository-maturity-assessment-workflow.md)

## Naming Model

- `prompts/`: reusable prompt library.
- `rikb-quick-start.md`: immediate run prompts.
- category folders: workflow-specific prompt collections.
