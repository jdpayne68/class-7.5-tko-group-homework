# RIKB Brainstorm

Use `$rikb-brainstorm` when the team has a problem worth exploring and hasn’t chosen a solution. Give it the project, who is affected, and the constraint that matters most.

```text
$rikb-brainstorm A new teammate struggles to tell whether the lab's security pipeline is healthy. Given the signals the repo already collects, suggest three improvements we could deliver in a week. Rank them by usefulness, effort, and risk.
```

You get options grounded in the repo’s current capabilities, with evidence for the observed problem and assumptions behind each idea. Exploration happens in chat by default. Once you pick an option, `$rikb-plan` can break it into changes and acceptance checks.

Give the agent read access to the relevant project or supply the source excerpts. An existing RIKB adds project history and constraints. With source alone, the skill can still suggest options and flag assumptions.

[Skill instructions](SKILL.md)
