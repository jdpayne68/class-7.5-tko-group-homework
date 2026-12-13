# RIKB Init

Use `$rikb-init` to give a project its first Repository Intelligence Knowledge Base. Open the project you want to document. In a monorepo, name the specific lab so its knowledge and evidence land together.

```text
$rikb-init Initialize a RIKB for the serverless lab in this checkout. Trace its application entry points, cite the configuration behind each finding, and show me where the baseline and validation results were saved.
```

Expect baseline records, an index and manifest, validation results, and an initial snapshot. If a partial RIKB exists, the skill checks what is already there and preserves prior work. The Golden installer supplies the framework files. The initialization workflow adds knowledge about this particular project. If the baseline already exists and the code has changed, use `$rikb-update`.

[Skill instructions](SKILL.md)
