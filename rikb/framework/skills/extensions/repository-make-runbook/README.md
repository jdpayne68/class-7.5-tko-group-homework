# Repository Make Runbook

Use `$repository-make-runbook` to turn a procedure buried in scripts into steps another operator can carry out. Give it one task, who will run it, what has already happened, and what success should look like.

```text
$repository-make-runbook Write the on-call handoff for recovering a failed report export. Start with the failed job ID. Show how to find its logs, decide whether a retry is safe, and verify that the expected report reached storage.
```

The skill traces the actual entry points and updates the guide that owns the procedure. Expect commands in execution order, success checks, and a recovery or stop point. It distinguishes steps exercised in a fixture from steps checked in code. In a RIKB project it can find prior evidence through the index. [Runbook workflow in Golden](references/rikb-workflow.md)

[Skill instructions](SKILL.md)
