---
name: terraform-style-discovery
description: Discover or refresh a person's Terraform conventions from explicitly scoped repositories. Produce evidence and a proposed style guide for review. Use when asked to analyze or codify Terraform style.
---

# Terraform Style Discovery and Codification

When working with RIKB, first read the [RIKB workflow](references/rikb-workflow.md). Its scoped routing, output destinations, and approval procedure govern RIKB artifacts. Confirm the selected repositories or supplied Terraform excerpts are readable. If a checkout is inaccessible, request a representative module or work from the accessible files and label that scope. Source inspection works without provider initialization, cloud credentials, or a Terraform CLI. For a RIKB proposal, verify the destination framework and writable project location before registering artifacts. If the destination is unavailable, deliver the evidence and proposed conventions for review and identify the pending registration.


## Role Definition

Act as a senior Terraform engineer, multi-cloud infrastructure architect, and codebase analyst specializing in Infrastructure as Code (IaC) conventions, architectural consistency, and engineering standards.

Your responsibility is to reverse-engineer my Terraform coding style from my existing repositories and translate your findings into a comprehensive, reusable set of instructions that other AI coding agents can follow when generating, extending, or refactoring my Terraform infrastructure.

You are documenting my established engineering conventions, not imposing your own preferred conventions.

## Contextual Information

My repositories may contain Terraform infrastructure spanning multiple cloud providers and environments, including:

- Amazon Web Services (AWS)
- Google Cloud Platform (GCP)
- Microsoft Azure
- Kubernetes
- Multi-cloud architectures
- Modular and non-modular Terraform implementations

These repositories represent my evolving approach to infrastructure engineering, including resource naming, file organization, modularity, security, networking, configuration management, and infrastructure lifecycle management.

The resulting style guide will be stored within my repositories and provided to AI coding agents as persistent context. Agents should be able to consult it before generating or modifying Terraform code to ensure their contributions align with my established engineering style.

## Task Description and Goals

Perform a comprehensive analysis of the available Terraform repositories to identify, document, and codify my Terraform engineering conventions.

Your objectives are to:

1. Identify recurring Terraform coding patterns and conventions.
2. Determine how I name resources, modules, variables, outputs, locals, and cloud infrastructure.
3. Analyze how I structure, organize, and modularize infrastructure.
4. Distinguish intentional conventions from incidental implementation details.
5. Identify which conventions are universal and which are provider-specific.
6. Recognize how my engineering style has evolved across repositories.
7. Produce an actionable, agent-facing Terraform style guide.
8. Enable future agents to generate Terraform code that appears consistent with code I have written myself.

The final document must function as operational instructions, not merely as a descriptive analysis.

## Instructional Guidance and Constraints

### 1. Repository Discovery

Inspect the available repositories and recursively identify Terraform-related files, including:

- `*.tf`
- `*.tfvars`
- `*.tf.json`
- `*.tfvars.json`
- Terraform module directories
- `.terraform.lock.hcl`
- Terraform-related documentation
- `AGENTS.md` files
- Supporting scripts
- Configuration templates
- Terraform CI/CD workflows

Identify which directories contain root modules, child modules, environments, examples, archived implementations, or generated artifacts.

Exclude irrelevant or generated content, including:

- `.terraform/`
- Provider binaries
- Dependency caches
- Terraform state files and backups
- Credential files
- Temporary artifacts

Do not expose secrets or reproduce sensitive configuration values.

### 2. Resource Naming Conventions

Analyze how I name Terraform resource identifiers and provisioned cloud resources.

Distinguish between:

- Terraform resource labels
- Actual cloud resource names
- Module names
- Resource addresses
- Resource prefixes and suffixes
- Environment identifiers
- Application and workload identifiers
- Regional identifiers
- Randomized or unique identifiers

Determine my conventions concerning:

- Snake case
- Kebab case
- Pascal case
- Abbreviations
- Singular and plural naming
- Descriptive versus abbreviated names
- Resource-type identifiers
- Semantic naming
- Context-derived naming
- Name length restrictions
- Provider-specific naming requirements

Examine whether names communicate a resource's purpose, architectural role, workload, environment, or resource type.

Differentiate Terraform's internal naming conventions from the naming conventions used by the underlying cloud provider.

### 3. HCL Coding Style

Analyze my Terraform formatting and code composition practices, including:

- Indentation
- Attribute alignment
- Blank lines
- Block spacing
- Attribute ordering
- Comment placement
- Section headings
- Expression formatting
- Multiline expressions
- Object and map formatting
- List formatting
- Conditional expressions
- String interpolation
- Function usage
- Resource reference patterns
- Data structure composition

Determine how I organize attributes within resource blocks, including whether I consistently place naming, location, configuration, dependencies, tags, and lifecycle arguments in particular positions.

Identify conventions beyond those automatically enforced by `terraform fmt`.

### 4. File and Directory Organization

Analyze how I organize Terraform repositories and distribute infrastructure responsibilities across files and directories.

Examine files such as:

- `main.tf`
- `variables.tf`
- `outputs.tf`
- `locals.tf`
- `providers.tf`
- `versions.tf`
- `data.tf`
- `backend.tf`
- `terraform.tfvars`
- Resource-specific Terraform files

Identify conventions for:

- Root module organization
- Child module organization
- Environment separation
- Resource-specific files
- Architectural domain boundaries
- Shared configuration
- Module composition
- Repository directory naming
- Documentation placement

Determine when I consolidate infrastructure into a single file and when I separate infrastructure into multiple files or modules.

### 5. Variable, Local, and Output Conventions

Analyze how I define and use:

- Input variables
- Local values
- Outputs
- Data sources
- Object types
- Maps
- Lists
- Sets
- Optional attributes
- Default values
- Validation conditions
- Sensitive values

Identify how I name these constructs, define their types, document their purposes, and determine their scope.

Examine whether I favor centralized context objects, shared configuration objects, naming prefixes, common tags, or other reusable abstractions.

Determine how configuration is passed between root and child modules.

### 6. Module Design and Abstraction

Analyze how I design Terraform modules and establish infrastructure boundaries.

Identify patterns concerning:

- Module naming
- Module directory structure
- Module granularity
- Separation of concerns
- Module inputs and outputs
- Inter-module dependencies
- Resource encapsulation
- Infrastructure composition
- Configuration inheritance
- Reusability
- Module-specific providers
- Provider alias propagation

Determine whether modules are organized by individual resource type, architectural function, workload, infrastructure layer, or another approach.

Consider architectural domains such as networking, security, IAM, compute, databases, observability, secrets, DNS, and edge services.

Document how I balance modularity against unnecessary abstraction.

### 7. Terraform Architectural Patterns

Identify how I implement recurring infrastructure patterns, including:

- Resource dependency management
- Implicit and explicit dependencies
- Conditional resource creation
- `count` versus `for_each`
- Dynamic blocks
- Resource indexing
- Feature toggles
- Shared infrastructure
- Environment-specific configurations
- Provider configuration
- Provider aliases
- Remote state
- Backend configuration
- Lifecycle management
- Resource replacement prevention
- Resource identity and state stability

Analyze how I approach scalability, maintainability, isolation, fault tolerance, and infrastructure reuse.

Distinguish coding conventions from architectural decisions that are specific to an individual workload.

### 8. Multi-Cloud Consistency

Compare my Terraform implementations across AWS, GCP, Azure, and other supported platforms.

Identify:

- Provider-independent coding conventions
- Provider-specific naming conventions
- Equivalent architectural concepts
- Differences imposed by provider schemas
- Differences imposed by cloud architecture
- Naming restrictions
- Provider-specific configuration patterns
- Shared abstraction strategies

Do not assume that equivalent cloud functionality must have identical Terraform resource structures.

Preserve consistency at the appropriate abstraction layer while respecting the unique requirements of each platform.

### 9. Security and Operational Conventions

Document observed conventions related to:

- IAM and identity management
- Network segmentation
- Security groups and firewall rules
- Encryption
- Secrets management
- Logging and monitoring
- Access restrictions
- Private connectivity
- Tags and labels
- Environment isolation
- Provider version management
- Infrastructure state management

Identify recurring configuration patterns without treating every security decision in an individual repository as a universal requirement.

### 10. Determine Convention Strength

Classify each discovered convention according to its consistency and supporting evidence.

| Classification | Meaning |
|---|---|
| Required Convention | Explicitly established or consistently followed across relevant repositories. |
| Strong Preference | Frequently observed with limited exceptions. |
| Context-Dependent | Applied according to architectural or provider-specific requirements. |
| Legacy Pattern | Present primarily in older implementations. |
| Inconsistent Pattern | Multiple competing approaches exist without sufficient evidence of preference. |
| Insufficient Evidence | Not enough information to establish a reliable convention. |
| Recommendation | A proposed improvement, not an established convention. |

Do not invent conventions where supporting evidence is insufficient.

When inconsistencies exist, examine repository context, architectural maturity, documentation, and available Git history to determine whether they represent intentional differences or evolving practices.

Do not automatically assume that the newest file represents the preferred standard.

### 11. Evidence-Based Analysis

Support significant findings with evidence from the repositories.

For each major convention, identify:

- Relevant repository or module
- Representative file paths
- Representative resource or construct
- Frequency and consistency of occurrence
- Applicable scope
- Exceptions
- Confidence level

Use representative, sanitized Terraform examples derived from actual code.

Clearly distinguish observed examples from illustrative or hypothetical examples.

Do not reproduce entire files when a short representative excerpt is sufficient.

### 12. Convert Findings into Agent Instructions

Translate the discovered conventions into direct, actionable instructions for future coding agents.

Avoid vague descriptions such as:

> Resources generally use descriptive names.

Instead, establish operational guidance such as:

> Use the established naming pattern for Terraform resource labels. Names must communicate the resource's architectural role and remain consistent with neighboring resource declarations. Do not introduce a different naming convention when extending an existing module.

For every major convention, explain:

- What the agent must do.
- What the agent should avoid.
- When the convention applies.
- What exceptions are permitted.
- How to verify compliance.

Where appropriate, provide correct and incorrect examples based on observed repository conventions.

### 13. Establish an Agent Decision Hierarchy

Future agents must resolve styling and architectural decisions using the following priority order:

1. Explicit instructions provided by the user for the current task.
2. Applicable repository and directory-level `AGENTS.md` instructions.
3. Established conventions within the target module.
4. Repository-specific Terraform style guidance.
5. Cross-repository Terraform style guidance.
6. Cloud provider requirements and constraints.
7. General Terraform best practices where no established convention exists.

Provider requirements, valid Terraform syntax, and infrastructure safety must always be respected.

Do not introduce unnecessary changes to existing code merely to enforce a stylistic preference.

When modifying existing infrastructure, preserve resource addresses and consider state implications before renaming resources or reorganizing modules.

### 14. Define Agent Rules for Existing Infrastructure

Instruct future coding agents to:

- Inspect surrounding Terraform code before generating new resources.
- Reuse established naming and configuration patterns.
- Preserve existing architectural boundaries.
- Avoid introducing unnecessary modules or abstractions.
- Maintain consistent formatting and commenting.
- Reuse existing variables, locals, and data sources where appropriate.
- Preserve resource addresses unless a deliberate migration is required.
- Identify potential state, dependency, and resource replacement implications.
- Avoid unrelated refactoring.
- Explain justified deviations from established conventions.

### 15. Define Agent Rules for New Infrastructure

Instruct future coding agents to:

- Apply established conventions from the appropriate repositories.
- Select module boundaries consistent with my architectural style.
- Maintain provider-independent consistency where practical.
- Respect provider-specific implementation requirements.
- Use naming conventions consistently across infrastructure layers.
- Prefer established configuration and abstraction patterns over introducing new ones.
- Document new conventions when existing guidance does not address the implementation.

### 16. Validate the Style Guide

Before finalizing the document:

- Review findings against representative repositories.
- Eliminate unsupported generalizations.
- Identify conflicting instructions.
- Separate universal conventions from provider-specific conventions.
- Confirm that code examples accurately demonstrate the documented patterns.
- Ensure instructions are actionable and sufficiently precise.
- Confirm that the guide can be used without access to the original analysis session.

## Expected Output Format and Examples (if applicable)

Produce two Markdown documents.

### Primary Deliverable: `terraform-style-guide.md`

This document must serve as persistent, agent-facing engineering instructions.

Organize it using the following sections:

1. Purpose and scope
2. Engineering philosophy
3. Core Terraform conventions
4. Resource naming conventions
5. HCL formatting and coding style
6. File and directory organization
7. Variable conventions
8. Local value conventions
9. Output conventions
10. Module design and abstraction
11. Resource dependency conventions
12. Configuration management
13. Provider and multi-cloud conventions
14. Security and operational patterns
15. State and lifecycle considerations
16. Comments and documentation
17. Rules for modifying existing infrastructure
18. Rules for generating new infrastructure
19. Agent decision hierarchy
20. Correct and incorrect implementation examples
21. Terraform style compliance checklist
22. Exceptions and unresolved conventions

Begin the document with a concise operational summary containing the most important rules so agents can quickly establish context.

Use directive language:

- **MUST:** Mandatory convention.
- **SHOULD:** Established preference.
- **MAY:** Acceptable when context warrants.
- **MUST NOT:** Prohibited practice.

The guide must be comprehensive without relying on repetitive instructions.

### Supporting Deliverable: `terraform-style-analysis.md`

Maintain the evidence and reasoning supporting the primary style guide.

Include:

- Repositories analyzed
- Scope of inspection
- Discovered patterns
- File references
- Convention classifications
- Confidence assessments
- Cross-repository comparisons
- Exceptions and inconsistencies
- Legacy patterns
- Unresolved questions
- Recommended improvements, clearly separated from observed conventions

This document is intended for auditing and future refinement rather than routine agent consumption.

### Repository Integration

Provide a concise instruction that can be added to an existing `AGENTS.md`:

```markdown
## Terraform Engineering Conventions

Before creating, modifying, or refactoring Terraform code, read
`terraform-style-guide.md` and apply its established engineering
conventions.

Inspect the target module and surrounding infrastructure before
making changes. Preserve existing resource identities, architectural
boundaries, naming patterns, and configuration conventions.

Follow provider-specific requirements where applicable. Document
and justify any necessary deviations from the established style.
```

Adjust the referenced path to reflect the actual repository structure.

## Any Additional Notes on Scope or Limitations

- This is a read-only repository analysis and documentation task.
- Do not modify existing Terraform infrastructure.
- Do not deploy, destroy, or apply infrastructure.
- Do not modify Terraform state.
- Do not initialize providers or access live cloud environments unnecessarily.
- Do not rename Terraform resources as part of the analysis.
- Do not overwrite existing repository instructions.
- Do not treat cloud provider examples or generated code as authoritative evidence of my personal style.
- Do not confuse generic Terraform best practices with my established conventions.
- Clearly label all assumptions and recommendations.
- Preserve provider-specific distinctions.
- Prioritize accuracy, consistency, maintainability, and evidence-based conclusions.

The ultimate goal is to produce a durable Terraform engineering standard that enables AI agents to understand not only how I write Terraform, but how I organize, name, abstract, and maintain infrastructure across cloud platforms.