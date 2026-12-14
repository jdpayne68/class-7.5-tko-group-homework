# RIKB Health

Use `$rikb-health` before relying on a project’s knowledge base for a handoff. It checks whether the records and references hold together and tells you which problems deserve attention first.

```text
$rikb-health Check this lab’s RIKB before our walkthrough. Run the health, path, and retrieval-policy checks. Group the findings by urgency and show me which file to inspect for each failure.
```

Give it the project root. Expect separate outcomes for the three checks, including errors, warnings, and any skipped checks. A clean structural result tells you the checked files and references passed. A claim about deployed behavior still needs current evidence. The default review leaves the RIKB untouched. Ask for specific repairs after reviewing the findings.

The automated checks use Python 3 and three validator scripts from the project or Golden. The retrieval check also needs the project’s own policy and schema. The YAML tools yq and yamllint extend coverage when available. You still get the checks that can run and a list of any skipped.

[Skill instructions](SKILL.md)
