# RIKB Update

Use `$rikb-update` when the implementation has changed and the project’s recorded knowledge needs to catch up. Point it at the diff, source files, or specific fact that changed.

```text
$rikb-update The incident publisher moved to the outbox dispatcher. Verify that against the current code, then refresh the affected pipeline records and derived reports. Show me what evidence changed and which validation checks passed.
```

The skill updates the record that owns each fact, then reconciles affected reports, index entries, and history. A meaningful change gets a new snapshot while earlier snapshots retain their original evidence. For a question such as “Who publishes incidents today?” use `$rikb-query`. Use your Golden upgrade command when you want to distribute a newer framework to the lab.

Bring an existing RIKB and access to write its records. The automated validators use Python 3. With a read-only checkout the skill can outline the proposed corrections and their evidence. If validation cannot run, the handoff identifies the outstanding checks.

[Skill instructions](SKILL.md)
