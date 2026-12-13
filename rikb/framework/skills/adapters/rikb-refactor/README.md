# RIKB Refactor

Use `$rikb-refactor` when you can name both the code you want to simplify and the behavior callers depend on. It can review a proposed refactor or carry out one you explicitly request.

```text
$rikb-refactor Consolidate the duplicate incident-formatting logic in the two notification handlers. Preserve their existing message fields and fallback text. Trace both call sites, make the smallest change, and run the relevant tests.
```

Give it the project and paths or symbols if you know them. For an implementation request, expect a scoped diff, checks on the callers’ behavior, and updates to affected RIKB records when needed. The handoff identifies the checks actually run and any behavior still needing verification. For a design review first, ask it to compare the two callers and propose the edit.

[Skill instructions](SKILL.md)
