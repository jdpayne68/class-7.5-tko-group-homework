# RIKB Skills

Use `$rikb-skills` when you’re unsure which RIKB command fits a task or why a teammate sees a different set of skills in another checkout. Run it from the project where you intend to work.

```text
$rikb-skills Show which RIKB skills this project has, which ones this Codex session can invoke, and what I should use to review a repository change before implementing it.
```

The inventory connects each registered name with its purpose, native Codex invocation, and any RIKB text aliases. It distinguishes discovery in the current session from a package merely being present on disk. For example, `$rikb-health` is a native skill name, while `/health` is a RIKB text convention. The lookup leaves the installation as it found it.

The active session’s skill catalog confirms which names you can invoke. If that catalog is unavailable, you can still get an inventory from the registry and local files, with runtime availability marked unknown.

[Skill instructions](SKILL.md)
