# Repository Intelligence Ontology

This ontology governs the Repository Intelligence Knowledge Base (RIKB).

It defines the concepts, relationships, evidence standards, reasoning chain, and advisory outputs used to construct each repository's persistent digital twin under its local `rikb/` directory. The ontology itself lives in `golden_rikb` as part of the canonical methodology.

The ontology is not merely a report outline. It is the conceptual model that allows repository evidence to become structured knowledge, findings, remediation, maturity progression, and historical intelligence.

---

A thorough repository intelligence ontology can be divided into six levels:

```text
1. Identity      — What is this repository?
2. Structure     — How is it organized?
3. Behavior      — What does it do?
4. Quality       — How well does it do it?
5. Context       — How does it operate within a larger system?
6. Advisory      — How should it improve, and how will improvement be validated?
```

Those six levels expand into the following intelligence dimensions and advisory outputs.

---

# I. Repository Identity

Identity describes the repo as an artifact before examining implementation details.

## 1. Purpose

**Definition:** The problem the repository exists to solve.

Questions:

* What outcome does it produce?
* Is it an application, library, infrastructure project, lab, template, or demonstration?
* Is its purpose explicit or inferred?
* Does the implementation match the stated purpose?

Example labels:

```text
Purpose: Educational lab
Purpose: Deployable cloud application
Purpose: Reusable Terraform module
Purpose: Portfolio demonstration
Purpose: Security automation tool
```

## 2. Scope

**Definition:** The boundary of responsibility assigned to the repository.

Scope answers:

```text
What belongs here?
What does not belong here?
```

A repo may be:

* single-purpose
* multi-service
* monorepo
* infrastructure-only
* application-only
* documentation-only
* mixed responsibility

A scope problem occurs when unrelated responsibilities accumulate without an organizing model.

## 3. Audience

**Definition:** The people expected to read, run, modify, or evaluate the repository.

Possible audiences:

* repository author
* classmates
* contributors
* operators
* security reviewers
* hiring managers
* customers
* automated tooling

Audience affects tone, documentation depth, examples, naming, and setup instructions.

## 4. Maturity

**Definition:** The repository’s stage of development and intended reliability.

Useful labels:

```text
Prototype
Experiment
Lab
Proof of concept
Minimum viable product
Production candidate
Production system
Archived project
```

A lab should not be judged by every production requirement, but it should clearly identify itself as a lab.

## 5. Repository Type

**Definition:** The architectural role the repository plays.

Common types:

```text
Application repository
Library repository
Infrastructure repository
Configuration repository
Platform repository
Documentation repository
Template repository
Learning repository
Monorepo
```

GitHub itself describes a repository as the unit that stores code, files, and revision history, but meaningful analysis requires identifying what role that unit serves. ([GitHub Docs][1])

---

# II. Information Architecture

Information architecture describes how repository knowledge is arranged for human and machine navigation.

## 6. Topology

**Definition:** The physical arrangement of directories and files.

This includes:

* directory depth
* directory responsibilities
* grouping strategy
* placement of configuration
* location of tests
* location of documentation
* location of deployment logic

Example classifications:

```text
Flat topology
Layered topology
Feature-based topology
Service-based topology
Environment-based topology
Monorepo workspace topology
```

## 7. Taxonomy

**Definition:** The conceptual categories used to group repository contents.

Topology is where files are located.

Taxonomy is why they are grouped together.

Example:

```text
src/
tests/
docs/
infrastructure/
scripts/
policies/
```

This taxonomy separates concerns by function.

Another project may use:

```text
services/
  authentication/
  billing/
  notifications/
```

That taxonomy separates concerns by business capability.

## 8. Naming Semantics

**Definition:** Whether names communicate responsibility accurately and consistently.

Analyze:

* repository name
* directory names
* filenames
* modules
* variables
* functions
* resources
* workflow jobs
* environment names

Naming can be classified by:

```text
Clarity
Specificity
Consistency
Domain alignment
Verb–noun accuracy
Abbreviation discipline
```

Examples:

```python
process_data()
```

is less informative than:

```python
validate_cognito_signup_event()
```

## 9. Discoverability

**Definition:** How easily a new reader can find what they need.

Discoverability depends on:

* predictable locations
* README navigation
* table of contents
* architecture diagrams
* meaningful filenames
* cross-links
* comments
* examples

A repository can contain excellent material but still be weak if important information is difficult to locate.

## 10. Navigational Flow

**Definition:** The intended reading or execution path through the repository.

For humans:

```text
README
  → architecture
  → prerequisites
  → deployment
  → validation
  → cleanup
```

For machines:

```text
workflow
  → build configuration
  → source
  → tests
  → artifact
  → deployment
```

A strong repository makes both paths understandable.

---

# III. Conceptual Architecture

This dimension identifies the mental model represented by the repository.

## 11. Domain Model

**Definition:** The important concepts, entities, and relationships represented in the code.

For example:

```text
User
Authentication session
API request
Security finding
Evidence record
Remediation event
```

Questions:

* What are the primary entities?
* What relationships exist?
* Are domain terms used consistently?
* Does the code reflect the real-world problem?

## 12. Responsibility Model

**Definition:** How work is divided among components.

Example:

```text
API Gateway  → accepts requests
Cognito      → authenticates users
Lambda       → performs application logic
DynamoDB     → stores records
EventBridge  → distributes events
WAF          → filters web traffic
```

A responsibility mismatch occurs when one component performs too many unrelated jobs.

## 13. Dependency Model

**Definition:** What each component relies on.

Dependencies may include:

```text
Internal modules
External libraries
Cloud services
Environment variables
Secrets
State stores
Network services
CI/CD systems
```

The analysis should distinguish:

* direct dependencies
* transitive dependencies
* runtime dependencies
* build dependencies
* operational dependencies

## 14. Boundary Model

**Definition:** Where trust, ownership, execution, and data boundaries exist.

Examples:

```text
Browser | API Gateway
API Gateway | Lambda
Lambda | DynamoDB
GitHub Actions | AWS account
Public subnet | Private subnet
Application code | Terraform
```

Boundaries matter because validation, authentication, encryption, and error handling should occur at them.

## 15. Abstraction Model

**Definition:** How complexity is hidden or exposed.

Questions:

* Are abstractions meaningful?
* Are they too broad?
* Are they too narrow?
* Do modules represent real responsibilities?
* Does abstraction reduce duplication?
* Does it obscure important behavior?

Example:

```text
Good abstraction:
create_security_finding()

Weak abstraction:
do_aws_stuff()
```

---

# IV. Behavioral Analysis

Behavior describes what the system does during execution.

## 16. Execution Model

**Definition:** How execution begins, progresses, and ends.

Possible execution models:

```text
Request-response
Event-driven
Scheduled
Batch
Streaming
Interactive CLI
Pipeline-driven
Controller/reconciliation loop
```

Example:

```text
HTTP request
  → API Gateway
  → Lambda
  → DynamoDB
  → response
```

versus:

```text
Security event
  → EventBridge
  → Lambda
  → evidence record
  → notification
```

These require different reliability and testing strategies.

## 17. Control Flow

**Definition:** The order in which decisions and operations occur.

Analyze:

* branches
* loops
* handlers
* state transitions
* early returns
* exception paths
* retries
* fallbacks

## 18. Data Flow

**Definition:** How data enters, changes, moves, and exits the system.

```text
Input
  → validation
  → normalization
  → processing
  → persistence
  → output
```

Questions:

* What data enters?
* Where is it transformed?
* Where is it stored?
* Where does sensitive data travel?
* What is returned or emitted?

## 19. State Model

**Definition:** What information persists between executions.

State may exist in:

* databases
* files
* Terraform state
* container volumes
* caches
* queues
* environment configuration
* cloud resources

A stateless Lambda function may still participate in a stateful system through DynamoDB.

## 20. Error Model

**Definition:** How failures are represented, propagated, logged, and recovered from.

Error categories:

```text
Validation errors
Authentication errors
Authorization errors
Dependency failures
Timeouts
Throttling
Conflict errors
Programming defects
Infrastructure failures
```

A complete analysis asks:

```text
Can the system distinguish expected failure from unexpected failure?
```

## 21. Lifecycle Model

**Definition:** How repository artifacts and deployed resources are created, changed, operated, and removed.

```text
Initialize
  → configure
  → deploy
  → verify
  → update
  → monitor
  → destroy
```

Terraform analysis, for example, must include not only resource creation but lifecycle, versioning, sensitive data handling, and operational workflow. ([HashiCorp Developer][2])

---

# V. Code Construction

This dimension examines how implementation logic is formed.

## 22. Modularity

**Definition:** The degree to which functionality is divided into coherent, replaceable units.

Evaluate:

* module responsibility
* coupling
* cohesion
* reuse
* import relationships
* module size

## 23. Separation of Concerns

**Definition:** Whether different kinds of responsibility are kept distinct.

Common concerns:

```text
Input handling
Business logic
Cloud API interaction
Persistence
Logging
Configuration
Presentation
Infrastructure definition
```

Example:

```python
def lambda_handler(event, context):
    # parsing
    # validation
    # business logic
    # database calls
    # response formatting
```

This may work, but it combines too many concerns in one function.

## 24. Coupling

**Definition:** How strongly one component depends on the details of another.

Types:

```text
Data coupling
Control coupling
Cloud-service coupling
Configuration coupling
Temporal coupling
Deployment coupling
```

High coupling makes changes ripple across the system.

## 25. Cohesion

**Definition:** How closely the responsibilities inside a component belong together.

A module containing only Cognito validation logic has high cohesion.

A module containing authentication, DynamoDB backups, badge generation, and Terraform helpers has low cohesion.

## 26. Duplication

**Definition:** Repeated logic, configuration, knowledge, or structure.

Duplication may occur in:

* code
* IAM policies
* Terraform resources
* workflows
* environment files
* documentation
* validation logic

Not all repetition is harmful. The deeper issue is duplicated knowledge that must change in several places.

## 27. Complexity

**Definition:** The cognitive and operational effort required to understand or modify the system.

Complexity can be:

```text
Algorithmic
Structural
Conditional
Configuration-based
Distributed-system
Operational
Organizational
```

A repository with little code can still be highly complex if it coordinates many cloud services.

## 28. Readability

**Definition:** How easily implementation intent can be understood.

Readability includes:

* naming
* formatting
* function size
* control-flow clarity
* comments
* typing
* file organization
* consistency

## 29. Maintainability

**Definition:** How safely and efficiently the repository can be changed over time.

Maintainability is not one property. It emerges from:

```text
Readability
Modularity
Testability
Documentation
Low coupling
Clear ownership
Predictable automation
```

## 30. Extensibility

**Definition:** How easily new behavior can be introduced without destabilizing existing behavior.

Questions:

* Can a new service be added?
* Can another environment be introduced?
* Can authentication be replaced?
* Can a new event type be supported?
* Does extension require copying large sections?

---

# VI. Configuration and Environment Model

## 31. Configuration Strategy

**Definition:** How values that vary across environments or deployments are represented.

Sources may include:

```text
Environment variables
Terraform variables
YAML files
Parameter stores
Secrets managers
CLI arguments
Defaults
```

## 32. Environment Separation

**Definition:** How development, test, staging, and production are distinguished.

Analyze:

* account separation
* directory separation
* workspace use
* state separation
* variable files
* naming
* credentials
* approval requirements

## 33. Secret Boundary

**Definition:** How sensitive values are created, stored, injected, rotated, and excluded from version control.

## 34. Reproducibility

**Definition:** Whether another person or automated system can recreate the same environment and result.

Reproducibility depends on:

* pinned versions
* declared dependencies
* deterministic commands
* complete configuration
* documented prerequisites
* stable build processes

## 35. Portability

**Definition:** How dependent the project is on one machine, account, region, operating system, or provider.

A path such as:

```text
/path/to/repository
```

is machine-specific.

A repository-relative path such as:

```text
./infrastructure
```

is portable.

---

# VII. Infrastructure and Deployment

## 36. Infrastructure Model

**Definition:** How compute, storage, networking, identity, and managed services are represented.

## 37. Provisioning Model

**Definition:** How infrastructure is created.

Examples:

```text
Manual console
Terraform
CloudFormation
AWS CDK
Shell scripts
Kubernetes manifests
Helm
```

## 38. Deployment Model

**Definition:** How code or configuration moves into a running environment.

Possible models:

```text
Manual deployment
Push-based CI/CD
Pull-based GitOps
Immutable image deployment
Serverless package deployment
Rolling deployment
Blue-green deployment
Canary deployment
```

## 39. State Ownership

**Definition:** Which tool or team is authoritative for a resource.

For Terraform:

```text
Terraform configuration
        ↓
Terraform state
        ↓
Cloud resource
```

A dangerous ambiguity occurs when the console and Terraform both manage the same attributes.

## 40. Drift Model

**Definition:** How divergence between declared configuration and real infrastructure is detected and resolved.

## 41. Destruction and Cleanup

**Definition:** Whether resources can be safely removed and whether cleanup is documented.

This is especially important in cloud labs because abandoned resources can create costs.

HashiCorp publishes a standard structure for reusable Terraform modules because consistent structure improves tooling, discoverability, and reuse. ([HashiCorp Developer][3])

---

# VIII. Security Model

## 42. Trust Model

**Definition:** What users, systems, inputs, identities, and dependencies are trusted—and why.

## 43. Identity Model

**Definition:** How human and machine identities are established.

Examples:

```text
Cognito users
IAM roles
GitHub OIDC identities
Kubernetes service accounts
API keys
```

## 44. Authorization Model

**Definition:** How allowed actions are determined.

Analyze:

* role boundaries
* policy scope
* resource scope
* conditions
* least privilege
* separation of duties

## 45. Input Security

**Definition:** How external input is validated, normalized, constrained, and rejected.

## 46. Data Protection

**Definition:** How data is protected:

```text
At rest
In transit
In logs
In backups
During processing
```

## 47. Dependency Security

**Definition:** How third-party packages, actions, modules, and images are selected and controlled.

## 48. Pipeline Security

**Definition:** How the build and deployment process resists tampering.

Analyze:

* workflow permissions
* secret exposure
* action pinning
* protected environments
* artifact integrity
* untrusted pull requests

GitHub’s secure-use guidance specifically treats workflows, untrusted code, third-party actions, and repository security features as distinct security concerns. ([GitHub Docs][4])

## 49. Supply-Chain Security

**Definition:** Whether software provenance and dependency integrity can be trusted.

This includes:

* dependency pinning
* SBOMs
* signed artifacts
* provenance
* protected branches
* review controls
* release integrity

OpenSSF Scorecard operationalizes this area through automated checks for repository security risks such as branch protection, dependency pinning, and update practices. ([Open Source Security Foundation][5])

## 50. Security Evidence

**Definition:** What artifacts prove security controls were performed.

Examples:

```text
Scan reports
Terraform plans
Approval logs
Test reports
CloudTrail records
SBOMs
Signed artifacts
Policy evaluation results
```

---

# IX. Verification Model

## 51. Testability

**Definition:** How easily behavior can be isolated, controlled, and verified.

## 52. Test Coverage

**Definition:** Which behaviors, risks, and boundaries are tested—not merely the percentage of lines executed.

Categories:

```text
Unit
Integration
Contract
Infrastructure
Security
Smoke
End-to-end
Resilience
```

## 53. Assertion Quality

**Definition:** Whether tests verify meaningful outcomes rather than only successful execution.

Weak:

```python
assert response is not None
```

Stronger:

```python
assert response["statusCode"] == 401
assert body["error"] == "invalid_token"
```

## 54. Failure-Path Verification

**Definition:** Whether expected failures are deliberately tested.

Examples:

* missing credentials
* invalid input
* denied IAM request
* unavailable dependency
* duplicate event
* timeout
* malformed configuration

## 55. Validation Automation

**Definition:** Whether checks run consistently through scripts or CI/CD.

---

# X. Operational Model

## 56. Observability

**Definition:** Whether internal system behavior can be understood from external outputs.

Three common signals:

```text
Logs
Metrics
Traces
```

## 57. Diagnosability

**Definition:** How quickly a failure can be located and explained.

Observability provides data.

Diagnosability means that data is structured and useful enough to identify the problem.

## 58. Reliability

**Definition:** The system’s ability to perform correctly over time and under expected failure conditions.

Analyze:

* retries
* timeouts
* idempotency
* dead-letter queues
* fallback behavior
* duplicate processing
* availability assumptions

## 59. Recoverability

**Definition:** How the system returns to a valid state after failure.

## 60. Scalability

**Definition:** How system behavior changes as load, data volume, users, or repository size increases.

## 61. Cost Awareness

**Definition:** Whether architectural and operational decisions expose, constrain, and clean up cost-generating resources.

## 62. Supportability

**Definition:** Whether another person can operate and troubleshoot the system without relying entirely on the original author.

---

# XI. Automation and Delivery

## 63. Workflow Architecture

**Definition:** How automated jobs are divided and sequenced.

```text
Lint
  → test
  → scan
  → build
  → plan
  → approve
  → deploy
  → verify
```

## 64. Trigger Model

**Definition:** Which events initiate automation.

Examples:

```text
Pull request
Push
Tag
Schedule
Manual dispatch
Release
External webhook
```

## 65. Gate Model

**Definition:** What conditions must be satisfied before progression.

Examples:

* successful tests
* security threshold
* peer review
* environment approval
* policy check
* signed artifact

## 66. Artifact Model

**Definition:** What the pipeline produces and how those outputs move between stages.

## 67. Release Model

**Definition:** How versions are identified, approved, documented, and distributed.

## 68. Rollback Model

**Definition:** How an unsuccessful release is reversed or mitigated.

---

# XII. Documentation and Communication

## 69. Documentation Architecture

**Definition:** How explanatory knowledge is divided across README files, docs, comments, diagrams, examples, and generated references.

## 70. Completeness

**Definition:** Whether documentation addresses the full user journey.

```text
Understand
  → install
  → configure
  → run
  → test
  → deploy
  → troubleshoot
  → clean up
```

## 71. Accuracy

**Definition:** Whether documentation agrees with the current code and workflow.

## 72. Tone

**Definition:** The social and professional voice used throughout the repository.

Tone dimensions:

```text
Instructional
Collaborative
Formal
Conversational
Promotional
Technical
Beginner-oriented
Expert-oriented
```

Tone should be judged against audience and purpose, not against one universal standard.

## 73. Style Consistency

**Definition:** Whether spelling, capitalization, headings, badges, code blocks, terminology, and formatting follow a stable pattern.

## 74. Visual Semantics

**Definition:** Whether diagrams, badges, icons, colors, and layout communicate information rather than merely decorate.

For badges, classify each component:

```text
Subject | Meaning
AWS WAF | Managed rules
Terraform | Infrastructure as Code
DevSecOps | Engineering practice
```

## 75. Evidence of Use

**Definition:** Whether the repository demonstrates that the project was actually executed.

Examples:

* screenshots
* test output
* sample API response
* architecture diagram
* deployment logs
* sanitized scan reports

---

# XIII. Version-Control and Collaboration Model

## 76. Commit Semantics

**Definition:** Whether commits describe coherent units of change.

## 77. History Quality

**Definition:** Whether repository history helps explain evolution and decisions.

## 78. Branching Model

**Definition:** How parallel work and release stabilization are managed.

## 79. Review Model

**Definition:** How changes are examined before acceptance.

## 80. Ownership Model

**Definition:** Who is responsible for components and decisions.

## 81. Contribution Model

**Definition:** How another developer can propose, test, and submit changes.

GitHub’s repository guidance treats documentation, repository security, maintenance, and collaboration practices as parts of overall repository health—not merely presentation. ([GitHub Docs][6])

---

# XIV. Governance and Policy

## 82. Standards

**Definition:** The technical and stylistic rules the repository expects contributors to follow.

## 83. Policy as Code

**Definition:** Whether rules are machine-enforced.

Examples:

```text
Terraform policy
GitHub branch rules
OPA/Rego
Sentinel
Lint rules
Security thresholds
```

## 84. Compliance Mapping

**Definition:** Whether controls map to an external framework or requirement.

Examples:

* CIS
* NIST
* organizational controls
* course requirements
* certification objectives

## 85. Decision Traceability

**Definition:** Whether important architectural choices and tradeoffs are documented.

Possible artifacts:

```text
ADRs
Issue discussions
Pull requests
Design documents
Commit history
```

---

# XV. Portfolio and Evaluation Value

## 86. Demonstrated Competency

**Definition:** What skills the repository proves through implementation.

This differs from listed competency.

A badge says:

```text
Terraform
```

Evidence says:

```text
Reusable modules, remote state, validation, security scanning, and CI plans
```

## 87. Technical Depth

**Definition:** Whether the project goes beyond surface-level service inclusion.

Using AWS WAF is not automatically deep.

Depth may include:

* rule selection rationale
* logging
* testing
* false-positive handling
* deployment automation
* operational evidence

## 88. Narrative Coherence

**Definition:** Whether the repository tells one understandable engineering story.

```text
Problem
  → design
  → implementation
  → security
  → deployment
  → validation
  → result
```

## 89. Authenticity

**Definition:** Whether the repository demonstrates original understanding rather than unexplained copied material.

## 90. Evaluability

**Definition:** How easily another person can determine whether the project works and whether the author understands it.

---

# XVI. Skill-First Command Interface

The Golden RIKB framework includes a command-facing skill ontology.

Slash commands are not separate from the knowledge model. They are explicit user intent signals that resolve into canonical skills, modifiers, protocols, workflows, and repository-local context.

## 91. Skill Intent

**Definition:** A user-facing request that explicitly asks the agent to resolve and execute a RIKB skill.

**Signal:** Input begins with `/`.

Examples:

```text
/init
/refresh
/safe/refactor
```

**Analysis Question:** Does the input request a known RIKB skill, alias, modifier composition, or repository-specific extension?

## 92. Command

**Definition:** The user-facing slash invocation.

Commands should be:

* short
* direct
* action-oriented
* memorable
* composable

Examples:

```text
/skills
/init
/update
/refactor
/overview
/brainstorm
/plan
```

**Analysis Question:** Which canonical skill identity does this command resolve to?

## 93. Alias

**Definition:** An alternate command form that resolves to a canonical skill identity.

Aliases must not create duplicate skills when behavior is the same.

Example:

```text
/start
  -> rikb-init

/refresh
  -> rikb-update
```

**Analysis Question:** Is this an independent capability, or merely another name for an existing skill?

## 94. Canonical Skill Identity

**Definition:** The stable internal name for a RIKB skill.

Canonical names preserve semantic precision even when user-facing commands are shorter.

Examples:

```text
rikb-init
rikb-update
rikb-refactor
rikb-overview
rikb-brainstorm
rikb-plan
```

**Analysis Question:** What single stable skill identity should own this capability?

## 95. Modifier

**Definition:** A composable behavior that adjusts execution without duplicating the underlying skill.

Initial core modifier:

```text
safe
```

`safe` applies maximum-safety interpretation while preserving RIKB's default safety model.

Examples:

```text
/safe-refactor
/safe/refactor
```

Both resolve to:

```text
modifier: safe
skill: rikb-refactor
```

**Analysis Question:** Is this behavior a separate skill, or a modifier that composes with existing skills?

## 96. Skill Resolution

**Definition:** The process of converting user intent into executable RIKB workflow behavior.

Canonical flow:

```text
User Intent
  -> Command
  -> Alias Resolution
  -> Modifier Resolution
  -> Canonical Skill
  -> RIKB Knowledge / Context
  -> Protocols
  -> Workflow
  -> Execution
```

**Analysis Question:** Are command, alias, modifier, skill, protocol, and workflow relationships explicit and traceable?

## 97. Skill Discovery

**Definition:** The capability to expose available RIKB skills in the current agent environment.

Core command:

```text
/skills
```

Skill discovery should reflect:

* Golden RIKB core skills
* repository-local RIKB skill extensions
* agent-native skills exposed by the runtime, when available

**Analysis Question:** Can a user discover what the agent can currently do without inspecting internal files?

## 98. Skill Backing Artifacts

**Definition:** The Golden prompts, protocols, workflows, and repository-local artifacts used to execute a canonical skill.

Examples:

```text
rikb-init
  -> rikb-init.md
  -> rikb-bootstrap-scaffold.md
  -> rikb-agent-orchestration.md

rikb-refactor
  -> prompts/workflow_optimization/knowledge-aware-refactoring-workflow.md
```

**Analysis Question:** Which artifacts supply the rules, context, and workflow for this skill?

## 99. Repository Skill Extension

**Definition:** A repository-local skill, alias, or workflow that extends Golden RIKB without redefining core semantics.

Repository-specific extensions may add local behavior, but they should inherit:

* slash intent
* alias resolution
* modifier composition
* safety rules
* validation expectations
* evidence discipline

**Analysis Question:** Is this extension compatible with Golden RIKB, or does it fragment the framework?

## 100. Command Safety

**Definition:** The safety interpretation applied during skill execution.

RIKB safety is active by default.

`/safe` requests maximum-safety behavior for operations involving:

* destructive changes
* irreversible changes
* broad modifications
* uncertain transformations
* data loss
* high-impact infrastructure or production behavior

**Analysis Question:** Does the command require additional inspection, user confirmation, validation, or rollback guidance?

# XVII. Epistemic Integrity

Golden RIKB must be able to reason about the trustworthiness and lifecycle of its own knowledge.

Knowledge is not authoritative merely because RIKB contains it. Meaningful knowledge should remain connected to source, evidence, validation, verification, context, time, state, and lineage.

## 101. Claim

**Definition:** A meaningful assertion made by RIKB about a repository, framework, workflow, source, risk, architecture, behavior, or remediation path.

Claims should be explicitly modeled when they affect findings, risks, architecture, remediation, maturity, safety, or future automation.

**Analysis Question:** What exactly is being asserted, and what would make the assertion wrong?

## 102. Source

**Definition:** The origin from which evidence or a claim is derived.

Examples:

```text
implementation
configuration
documentation
test
schema
runtime output
generated artifact
external source
repository structure
git metadata
```

**Analysis Question:** What source produced this knowledge, and what is that source authoritative for in this context?

## 103. Source Authority

**Definition:** The contextual authority of a source for a specific claim, domain, layer, and time.

Authority is not global.

A README may be authoritative for intended usage but stale for actual behavior. Implementation may be authoritative for encoded behavior but not for runtime execution if the code path is unused.

**Analysis Question:** Why should this source be trusted for this particular claim?

## 104. Evidence Strength

**Definition:** The degree to which evidence supports a claim.

Evidence strength is separate from source authority and model confidence.

**Analysis Question:** Does the evidence demonstrate the claim, merely suggest it, or fail to establish it?

## 105. Validation

**Definition:** Confirmation that an artifact, structure, reference, or data item satisfies expected rules.

Examples:

```text
YAML parses
stable IDs are unique
cross-references resolve
required files exist
Markdown links resolve
```

**Analysis Question:** Does this RIKB artifact satisfy its expected structure and references?

## 106. Verification

**Definition:** Confirmation that a claim is correct in its context.

Verification strategies include:

```text
structural
referential
semantic
cross-source
behavioral
runtime
historical
```

**Analysis Question:** What kind of verification is appropriate for the consequence of being wrong?

## 107. Knowledge State

**Definition:** The lifecycle status of a claim or knowledge item.

Semantic states include:

```text
unknown
observed
supported
corroborated
verified
conflicting
stale
superseded
invalidated
unverifiable
```

**Analysis Question:** What is the current epistemic state of this knowledge, and why?

## 108. Temporal Validity

**Definition:** The time, version, source state, or repository commit for which knowledge is believed valid.

**Analysis Question:** Was this true before, is it believed current, or has it become stale, superseded, or invalidated?

## 109. Revalidation Trigger

**Definition:** A source, evidence, framework, ontology, protocol, or repository change that causes existing knowledge to require rechecking.

**Analysis Question:** Which claims, findings, reports, metrics, or remediation items depend on the changed source?

## 110. Conflict

**Definition:** A meaningful disagreement between evidence, sources, claims, interpretations, or generated knowledge.

Conflicts should be preserved and reconciled rather than silently overwritten.

**Analysis Question:** Are sources disagreeing, is knowledge stale, did the repository evolve, or did RIKB previously interpret evidence incorrectly?

## 111. Reconciliation

**Definition:** The process of resolving or preserving changed or conflicting knowledge while maintaining provenance and reasoning.

Possible outcomes:

```text
retain
revalidate
supersede
invalidate
defer
preserve unresolved conflict
```

**Analysis Question:** What should change, what should remain, and what lineage should be preserved?

## 112. Lineage

**Definition:** The relationship between previous and current knowledge when meaningful understanding changes.

Example:

```text
CLAIM-001
  status: superseded
  superseded_by: CLAIM-002
```

**Analysis Question:** What changed, why did it change, and which evidence caused the change?

## 113. Semantic Idempotency

**Definition:** The property that repeated RIKB operations against equivalent source state, framework state, and relevant inputs converge on the same semantic knowledge state.

This does not require byte-for-byte identical prose.

**Analysis Question:** Did this run add real knowledge, or did it create duplicate, contradictory, or noisy artifacts?

## 114. Minimal Knowledge Mutation

**Definition:** The principle that RIKB updates should alter only affected knowledge unless full regeneration is justified.

**Analysis Question:** What is the smallest reliable update that preserves correctness, lineage, and auditability?

## 115. Self-Integrity

**Definition:** RIKB's ability to validate the health of its own framework, ontology, contracts, skill registry, aliases, references, and lifecycle behavior.

**Analysis Question:** Are Golden RIKB's own rules internally consistent and safely inherited by repository-local RIKBs?

# The Meta-Analysis Process

The dimensions above define **what can be analyzed**. A thorough method also needs to define **how judgments are formed**.

Use this sequence for every dimension:

```text
1. Observe
2. Classify
3. Compare
4. Explain
5. Evaluate
6. Prioritize
7. Remediate
8. Validate
```

## Observe

Record what exists without judgment.

```text
Observation:
The repository has three workflow files.
```

## Classify

Assign the observation to a conceptual category.

```text
Classification:
CI/CD → Workflow architecture
```

## Compare

Compare against stated goals, internal consistency, or authoritative conventions.

```text
Comparison:
Two workflows perform the same dependency installation.
```

## Explain

Describe why the observation matters.

```text
Explanation:
Duplicated pipeline logic increases maintenance effort and can cause workflows
to use different dependency versions.
```

## Evaluate

Assign a quality judgment.

```text
Evaluation:
Moderate maintainability concern.
```

## Prioritize

Determine urgency and sequence.

```text
Priority:
Medium — consolidate after fixing credential exposure.
```

## Remediate

Convert the evaluation into a practical engineering improvement.

```text
Remediation:
Replace static credentials with GitHub OIDC and an IAM role scoped to the deployment workflow.
```

## Validate

Define how another engineer can prove the issue is resolved.

```text
Validation:
The deployment workflow succeeds without repository-stored AWS access keys, and IAM permissions are limited to required deployment actions.
```

---

# Recommended Finding Schema

Each finding should use the same structure:

```yaml
dimension: "Security"
aspect: "Pipeline security"
observation: "AWS access keys are stored as long-lived repository secrets."
evidence:
  - ".github/workflows/deploy.yml:34"
interpretation: "The pipeline authenticates with static IAM credentials."
comparison: "Short-lived federated credentials are preferred for GitHub Actions deployments to AWS."
impact:
  security: "high"
  maintainability: "medium"
  reliability: "medium"
  onboarding: "low"
  portfolio_value: "high"
confidence: "high"
severity: "high"
priority: "immediate"
recommendation_direction: "Replace static keys with GitHub OIDC and an IAM role."
remediation:
  objective: "Remove long-lived cloud credentials from repository configuration."
  implementation_strategy: "Create an AWS IAM OIDC provider and deployment role, then update the workflow to assume that role."
  estimated_effort: "moderate"
  dependencies:
    - "AWS IAM access"
    - "GitHub Actions workflow update"
  risk_of_change: "moderate"
  expected_benefit: "Lower credential exposure risk and stronger deployment security posture."
  validation_steps:
    - "Confirm repository secrets no longer contain AWS access keys."
    - "Run the deployment workflow successfully using OIDC."
    - "Review IAM policy scope for least privilege."
  success_criteria: "Deployment succeeds with temporary credentials and no static AWS keys stored in GitHub."
  follow_up_opportunities:
    - "Add branch protection around deployment workflows."
    - "Add workflow permissions hardening."
```

This prevents analysis from becoming a collection of opinions and turns every major finding into an engineering action.

---

# Advisory Extension

The ontology is not only descriptive. It is also an engineering advisory ontology: it defines how repository evidence becomes findings, how findings become remediation, and how remediation becomes a validated maturity path.

A complete repository intelligence should answer:

```text
What was observed?
Why does it matter?
What should be done?
How should it be done?
How will success be verified?
What maturity improvement will result?
```

The advisory layer prevents the analysis from stopping at critique. It converts findings into prioritized, validated, maturity-aware improvement work.

---

# Weighted Repository Review Rubric

Use a weighted rubric when repository analyses need to be comparable across multiple projects.

Score each dimension from 0 to 5:

```text
0 = Not present / no evidence
1 = Very weak
2 = Developing
3 = Adequate
4 = Strong
5 = Excellent
```

Recommended default weights:

```text
Architecture And System Design        15%
Information Architecture              10%
Code Construction And Maintainability 10%
Infrastructure And Deployment         10%
Security And Trust                    15%
Verification And Testing              10%
Automation And Delivery               10%
Operations And Reliability            10%
Documentation And Onboarding          10%
```

For every score include:

* score
* rating
* confidence
* evidence
* explanation

Do not produce numerical scores without explaining them.

For portfolio-oriented repositories, also evaluate these non-weighted signals:

```text
Portfolio Credibility
Competency Demonstration
Professional Presentation
Interview Readiness
```

---

# Remediation Priority Matrix

Summarize recommendations with an impact, effort, risk, and priority matrix.

```markdown
| Recommendation | Impact | Effort | Risk | Priority |
| -------------- | ------ | ------ | ---- | -------- |
```

Priority should be determined by:

* security impact
* engineering value
* maintainability
* portfolio value
* technical debt reduction
* dependency order
* operational risk reduction

---

# Maturity Progression Model

Every major weakness should map to a maturity progression.

Use this form:

```text
Current State
↓
Recommended State
↓
Future Mature State
```

Example:

```text
Current State:
Single Terraform file.

Recommended State:
Terraform split into coherent resource files.

Future Mature State:
Reusable Terraform modules with validation, examples, and automated checks.
```

This keeps recommendations proportional. A lab may only need the recommended state. A production candidate may need the future mature state.

---

# Engineering Roadmap Model

Organize improvements into phases.

## Phase 1: Repository Hygiene

Focus on:

* documentation
* naming
* formatting
* linting
* broken links
* small refactors
* basic validation

## Phase 2: Structural Quality

Focus on:

* module organization
* directory structure
* configuration model
* tests
* reusable scripts
* clearer boundaries

## Phase 3: Architecture And Security

Focus on:

* infrastructure architecture
* CI/CD
* security controls
* automation
* least privilege
* secrets handling
* dependency management

## Phase 4: Operational Excellence

Focus on:

* observability
* reliability
* scalability
* rollback
* incident response
* production readiness

Each phase should include:

* objective
* recommendations
* dependencies
* expected benefit
* validation method

---

# Learning Opportunity Mapping

For educational, portfolio, and growth-oriented repositories, map significant findings to engineering concepts.

Example:

```text
Finding:
High coupling between Lambda handler and DynamoDB.

Underlying Concept:
Separation of Concerns

Suggested Topics:
- Dependency Injection
- Repository Pattern
- Clean Architecture

Suggested Exercises:
- Extract persistence into a service layer.
- Add unit tests around the handler without calling DynamoDB.
```

This transforms repository improvement into skill development.

---

# Engineering Dashboard Output

A complete analysis should end with an Engineering Dashboard.

```markdown
# Engineering Dashboard

## Repository Health Score

| Area | Score | Rating | Confidence |
| ---- | ----- | ------ | ---------- |
| Overall |  |  |  |
| Architecture |  |  |  |
| Security |  |  |  |
| Maintainability |  |  |  |
| Automation |  |  |  |
| Documentation |  |  |  |
| Portfolio Readiness |  |  |  |

## Top 10 Priorities

| Rank | Recommendation | Impact | Effort | Risk | ETA |
| ---- | -------------- | ------ | ------ | ---- | --- |

## Immediate Next Actions

- [ ] Action 1
- [ ] Action 2
- [ ] Action 3

## This Week

- [ ] Action 1
- [ ] Action 2
- [ ] Action 3

## This Month

- [ ] Action 1
- [ ] Action 2
- [ ] Action 3

## Long-Term

- [ ] Action 1
- [ ] Action 2
- [ ] Action 3

## Estimated Repository Maturity

Current:

↓

After Phase 1:

↓

After Phase 2:

↓

After Phase 3:

## Technical Debt Forecast

Current Technical Debt:

Expected Reduction After Roadmap:

Highest Remaining Risks:

## Expected Outcomes

- Improved maintainability
- Improved security posture
- Improved developer experience
- Reduced operational risk
- Increased portfolio credibility
- Higher engineering maturity
```

The dashboard turns the analysis into a usable execution plan.

---

# Important Distinctions

A strong analysis separates concepts that are often mixed together:

```text
Structure      ≠ Architecture
Style          ≠ Quality
Documentation  ≠ Correctness
Complexity     ≠ File count
Security tools ≠ Security posture
Tests present  ≠ Behavior verified
CI/CD present  ≠ Safe delivery
Badges present ≠ Competency demonstrated
```

The most important distinction is:

```text
Observation ≠ Interpretation ≠ Judgment ≠ Recommendation
```

Example:

```text
Observation:
main.py contains 640 lines.

Interpretation:
HTTP handling, database access, and authorization are located in one module.

Judgment:
The module has low separation of concerns and is difficult to test independently.

Recommendation:
Extract request validation and persistence into separate modules.
```

“640 lines is bad” would be a weak analysis because the number alone does not establish the design problem.

---

# Compact Master Taxonomy

For practical use, the 90 aspects can be consolidated into 15 primary categories:

```text
01. Identity
02. Scope and audience
03. Information architecture
04. Conceptual architecture
05. Runtime behavior
06. Code construction
07. Configuration and environments
08. Infrastructure and deployment
09. Security and trust
10. Verification and testing
11. Operations and reliability
12. Automation and delivery
13. Documentation and presentation
14. Version control and governance
15. Portfolio and competency evidence
```

That is the fundamental ontology I would use across repositories that need repeatable engineering review, remediation planning, and maturity assessment.

### Study References

* GitHub repository concepts: [GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories) ([GitHub Docs][1])
* GitHub repository best practices: [GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories) ([GitHub Docs][6])
* Secure GitHub Actions usage: [GitHub Docs](https://docs.github.com/en/actions/reference/security/secure-use) ([GitHub Docs][4])
* Open-source repository security checks: [OpenSSF Scorecard](https://openssf.org/projects/scorecard/) ([Open Source Security Foundation][7])
* Terraform configuration style and organization: [HashiCorp Developer](https://developer.hashicorp.com/terraform/language/style) ([HashiCorp Developer][2])
* Terraform module structure: [HashiCorp Developer](https://developer.hashicorp.com/terraform/language/modules/develop/structure) ([HashiCorp Developer][3])
* Python package organization: [Python Packaging Authority](https://packaging.python.org/tutorials/packaging-projects/) ([Python Packaging][8])

### Micro-task

Take one repository and write only these five statements before evaluating it:

```text
Purpose:
Audience:
Repository type:
Primary execution model:
Primary trust boundary:
```

### Quick Quiz

Why should an analysis record an **observation** separately from its **judgment**?

[1]: https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories?utm_source=chatgpt.com "About repositories - GitHub Docs"
[2]: https://developer.hashicorp.com/terraform/language/style?utm_source=chatgpt.com "Style Guide - Configuration Language | Terraform"
[3]: https://developer.hashicorp.com/terraform/language/modules/develop/structure?utm_source=chatgpt.com "Standard Module Structure | Terraform"
[4]: https://docs.github.com/en/actions/reference/security/secure-use?utm_source=chatgpt.com "Secure use reference - GitHub Docs"
[5]: https://openssf.org/blog/2022/01/19/reducing-security-risks-in-open-source-software-at-scale-scorecards-launches-v4/?utm_source=chatgpt.com "Reducing Security Risks in Open Source Software at Scale"
[6]: https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories?utm_source=chatgpt.com "Best practices for repositories"
[7]: https://openssf.org/projects/scorecard/?utm_source=chatgpt.com "OpenSSF Scorecard – Open Source Security Foundation"
[8]: https://packaging.python.org/tutorials/packaging-projects/?utm_source=chatgpt.com "Packaging Python Projects"
