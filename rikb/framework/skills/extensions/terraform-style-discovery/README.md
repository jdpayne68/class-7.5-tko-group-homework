# Terraform Style Discovery

Use `$terraform-style-discovery` when a team wants to write down the Terraform conventions it actually uses. Point it at representative repositories or modules, name the providers in scope, and specify where the style proposal belongs. A local checkout or representative Terraform excerpt is sufficient for analysis. Saving a RIKB proposal also requires an initialized, writable destination project.

```text
$terraform-style-discovery Compare our AWS lab roots and shared modules. Show recurring conventions for filenames, resource names, and input variables. Cite examples, flag exceptions, and draft a proposed style guide for the lab's RIKB.
```

Expect a guide you can review alongside the evidence. It should distinguish a pattern repeated across modules from a one-off decision. In a project RIKB, the evidence and proposed revision are recorded separately. An owner can then approve that specific revision for its stated scope before it becomes the current guide. [RIKB review and approval workflow](references/rikb-workflow.md)

[Skill instructions](SKILL.md)
