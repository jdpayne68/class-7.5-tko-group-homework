# RIKB Query

Use `$rikb-query` when you want to answer a specific question about a repository and see the files that support the answer. Open the target repo in Codex. If it contains several labs or apps, name the one you mean.

## Ask a focused question

```text
$rikb-query In the serverless lab, which component publishes incident notifications to SNS? Show me where that is implemented.
```

Expect a short answer naming the component and linking to the relevant source. The skill uses the project’s Repository Intelligence Knowledge Base (RIKB) to find leads and checks the implementation. It can also work directly from source when the project has no RIKB.

## Follow a handoff

```text
$rikb-query trace-flow In the serverless lab, follow a WAF finding from the correlation agent to the SOAR response agent. What triggers each handoff?
```

Use `trace-flow` when the order matters. Give it a starting event and a destination. You’ll get an ordered path showing what each component passes to the next, with evidence for each step. For example, configuration can show where an event is routed. Confirming that a particular event arrived takes runtime evidence.

A query is read-only. If you want a verified finding recorded in the project’s knowledge base, ask for `$rikb-update` afterward.

[Skill instructions](SKILL.md)
