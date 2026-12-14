# Upgrade an initialized RIKB project

From the project that owns the RIKB, ask:

`$rikb-upgrade upgrade this project's installed framework.`

You need Git, Python 3.9+ and the current standalone rikb-init package in your Codex skills directory. The result is a local framework upgrade with the installer's conflict checks and rollback backups. Ask for a preview to inspect the plan first. Missing installation records and modified framework files are reported for review. See [skill instructions](SKILL.md).

Maintainers can point their personal `skills/rikb-init` entry directly at Golden’s `skills/adapters/rikb-init/`. In an initialized host, `$rikb-upgrade` uses the live Golden launcher through that link. Packaged installations continue to use the bundled launcher.
