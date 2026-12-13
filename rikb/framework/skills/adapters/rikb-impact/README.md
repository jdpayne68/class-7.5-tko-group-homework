# RIKB Impact

Use `$rikb-impact` before changing a contract that other code or people consume. Point it at a proposed change or a diff. Say what a caller would see differently so the skill can follow that change past its first use.

```text
$rikb-impact We want to rename the application field in incident events. Trace the consumers through delivery, storage, and reporting. Which readers would break, which effects are inferred, and what compatibility checks should we run?
```

The result ties each likely consequence to a consumer, a source reference, and the conditions under which it matters. External consumers with insufficient evidence stay marked as unknown. Use this read-only assessment to decide the scope, then ask `$rikb-plan` to sequence the work.

[Skill instructions](SKILL.md)
