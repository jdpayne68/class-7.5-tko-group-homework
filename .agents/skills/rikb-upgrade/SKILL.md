---
name: rikb-upgrade
description: Upgrade an existing project's pinned RIKB framework from the currently installed standalone rikb-init skill.
---

Use this for a framework upgrade. To refresh findings, use $rikb-update. From the selected RIKB host directory, locate the user's installed rikb-init skill (default CODEX_HOME or ~/.codex). The helper prefers assets/golden_rikb/rikb in a complete package and also resolves a personal symlink to the verified Golden skills/adapters/rikb-init directory. Project-local rikb/framework is a destination, not a distribution.

Run the sibling upgrade.py with Python 3.9+ and the explicit host path. Use --dry-run for preview requests. It checks the packaged launcher and installation record, invokes the ordinary conflict-preserving installer, and returns its exit status. Example from an initialized host: python3 .agents/skills/rikb-upgrade/upgrade.py .
Report the selected target and success, conflict, or missing prerequisite. Preserve locally edited files. If the current standalone package is missing, ask the teammate to install the shared rikb-init package. If the record is missing, explain that the host needs a separate initialization or legacy migration. Do not bootstrap, stage, commit, push, or overwrite conflicts as part of an upgrade.
