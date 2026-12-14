# RIKB Init

Use `$rikb-init` to give a project its first Repository Intelligence Knowledge Base. Open the project you want to document. In a monorepo, name the specific lab so its knowledge and evidence land together.

```text
$rikb-init Initialize a RIKB for the serverless lab in this checkout. Trace its application entry points, cite the configuration behind each finding, and show me where the baseline and validation results were saved.
```

Expect baseline records, an index and manifest, validation results, and an initial snapshot. If a partial RIKB exists, the skill checks what is already there and preserves prior work. The Golden installer supplies the framework files. The initialization workflow adds knowledge about this particular project. If the baseline already exists and the code has changed, use `$rikb-update`.

The project keeps `rikb/` in Git so a teammate cloning it receives the same knowledge, snapshots and framework.

Use a writable project directory. The standalone skill includes Golden in `assets/golden_rikb/`. Copy the entire `rikb-init` folder into `~/.codex/skills/`, open the target project in a fresh Codex session, and invoke `$rikb-init`. Python 3.9 or later runs the installer. An existing installation can use its pinned framework. Git is needed to verify tracking, and Python runs the validators. With read-only access you can still get an inventory and the steps required to finish.

[Skill instructions](SKILL.md)

Maintainers can point their personal `skills/rikb-init` entry directly at Golden’s `skills/adapters/rikb-init/`. In an initialized host, `$rikb-upgrade` uses the live Golden launcher through that link. Packaged installations continue to use the bundled launcher.
