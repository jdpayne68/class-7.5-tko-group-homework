# Codex skills integration

Edit each capability in its hyphenated source folder, for example `skills/adapters/rikb-health/SKILL.md`. The registry records this framework-relative path in `source_skill` and the host-relative path in `codex_skill`. Golden’s `.agents/skills/rikb-health` links to the source for discovery during authoring. Installation writes a regular file at `.agents/skills/rikb-health/SKILL.md`, so the folder matches the registered YAML name and the skill works after the host is moved. Add a capability only when its intent differs from existing workflows, not for each validator or alias.

## Discovery and portable installation

Codex discovers project skills through `.agents/skills` in the active project/ancestor scope. A Golden template nested elsewhere in a checkout, or `rikb/.agents/skills`, is not sufficient for a session working at the host root. Install adapters at `TARGET_REPOSITORY_ROOT/.agents/skills/`. Use `$rikb-health` explicitly or natural language such as “check my RIKB,” “refresh the knowledge base,” or “what does this component depend on?” Descriptions support automatic selection; exact triggering depends on the runtime. RIKB `/health` and `/refresh` are text aliases only when delivered to the agent; these files do not register native slash commands. Reload the session if new skills are not listed.

From a known Golden template, preview and install with explicit paths (quote runtime paths):

```sh
python3 "$GOLDEN/tools/rikb_install_codex_skills.py" "$REPO"
python3 "$GOLDEN/tools/rikb_install_codex_skills.py" "$REPO" --apply
```

Output follows the workstation shell conventions: a header and concise `INFO`, `OK`, `WARN`, and `ERROR` messages. Default output is short. Add `-v` or `--verbose` to either entry point (or the `rikbin` / `rikbup` aliases) for individual planned or completed files. The header is `RIKB INSTALLATION` for initialization and `RIKB UPGRADE` for upgrades. Errors and warnings go to stderr; redirected output has no ANSI color. `TERM=dumb` and `NO_COLOR` disable color. Exit codes remain 0 for success, 1 for installation errors, and 2 for argument errors.

`GOLDEN` and `REPO` are runtime shell variables supplied for this invocation, not persisted absolute paths. The installer requires a separate existing target directory. It copies adapters, a pinned methodology bundle to `rikb/framework/`, validators and schemas to `rikb/tools/` and `rikb/schemas/`, and missing default policies. It writes `.agents/rikb.md` and creates host `AGENTS.md` only if absent. When host instructions exist, merge the short integration guidance into the appropriate project instruction file without replacing existing rules. `.agents/rikb.md` alone is not automatically loaded as project instructions.

Run the installer from a complete Golden source, not its pinned `rikb/framework/` copy (which contains the adapter sources but omits the Golden launcher). Already installed skills can bootstrap or refresh their host without rerunning the installer; verify the installed assets first.

Installation is part of requested RIKB bootstrap; do not run it during read-only queries. Preview is read-only. Apply creates missing files after conflict preflight, refuses destination symlinks, and preserves existing differing files by stopping. Existing policies belong to the repository and remain unchanged. A repeat on unchanged files is a no-op. On partial IO failure, report created files and rerun preview; do not claim atomic rollback. Do not use force-overwrite to upgrade. Review the differences, preserve local adaptations and history, and reconcile intentionally within the user's scope.

The installed framework is a versioned local copy of Golden methodology, not a second project knowledge base. `installation.json` inventories portable paths and content hashes for installed assets; it is installation provenance, not the RIKB index or an analysis snapshot. Do not edit framework files to record project facts. Do not automatically synchronize a live instance whenever Golden changes. For a framework upgrade, explicitly review changes against installed hashes, preserve local modifications, and update the installation record after reconciliation.

## Domain skill extensions

The core registry links to [domain skill extensions](skills/extensions.yaml). Their bundled packages travel under `rikb/framework/skills/extensions/` with new installations and reviewed upgrades. They remain available through the RIKB task route in a relocated checkout. The installer leaves existing host `AGENTS.md` and local policies in place. For an existing host, merge the relevant lines from the installed `.agents/rikb.md` into the project's instructions when needed.

Native Codex discovery is separate. On the authoring machine, `~/.agents/skills/terraform-style-discovery` can link to Golden's canonical package. Before replacing a standalone install, compare the complete package and move the original to a backup directory outside `~/.agents/skills/`. Verify the link and native skill listing. To restore, unlink the global entry after checking it still points to Golden, then move the backed-up directory back. Keep global links and machine-specific locations out of committed framework references.

For personal Codex discovery, link each core `rikb-*` folder from the personal skill directory to its maintained source under Golden’s `skills/adapters/`. This makes `$rikb-init` available even in a fresh project. Each skill selects the requested project independently, uses its pinned framework when available, and can follow its personal symlink back to Golden. Existing project installations keep their pinned versions until upgraded. The native runbook skill also works in repositories without a RIKB.

## Bootstrap and refresh integration

After installing, the initialization agent must still create real repository intelligence. Register `framework/installation.json`, methodology, schemas, tools, and local policies in `rikb/index.yaml` and `manifest.yaml` using RIKB-relative paths. Use `artifact_type: framework` for methodology assets and `tool` for validators. Mark detailed framework assets and historical snapshots `default_retrieval: false` with purpose/tags and appropriate retrieval cost so ordinary questions do not load the entire framework. Host `.agents/skills` and instruction paths belong in `inventory/files.yaml` as repository-relative paths, not invented RIKB-relative paths. Reconcile metadata when skill installation changes.

Preserve all prior snapshots. For meaningful knowledge changes create a unique `snapshots/YYYY_MM_DD/<execution_id>/` record following the existing snapshot contract, with affected artifacts, evidence, validation results, and lineage. Never overwrite a previous run on the same day. Semantically unchanged runs and read-only queries/health checks do not require knowledge mutations or new snapshots. Golden is a specification: it has no project manifest, index, or analysis snapshot to regenerate.

## Tool contracts

Run these separately with explicit paths. All three are read-only and return nonzero on detected errors:

```sh
python3 "$REPO/rikb/tools/rikb_health_check.py" "$REPO"
python3 "$REPO/rikb/tools/rikb_validate_paths.py" "$REPO"
python3 "$REPO/rikb/tools/rikb_validate_retrieval_policy.py" "$REPO/rikb"
```

The retrieval validator takes the policy directory, not the project root, and needs `schemas/retrieval-policy.schema.yaml` alongside that policy. It checks policy shape, not full schema semantics. Health checks structure, references, JSON, and available YAML tooling; it does not invoke the other two validators or prove claims true. Read output as well as exit codes. Optional `yq`/`yamllint` absence reduces coverage; record skips and warnings. If local scripts are missing, run the corresponding Golden script with the same explicit target arguments if available. Missing local schemas must be reported; do not validate Golden's policy and claim that validates a project's edited policy. Do not install packages implicitly.

Health is read-only unless repairs are requested. Existing authorization to repair is sufficient; do not ask repeatedly. Knowledge refreshes update owning structured artifacts before derived reports, preserving IDs, provenance, and meaningful history. Source changes require a requested implementation task. Report commands, exit statuses, skips, and remaining uncertainty; never equate structural success with factual verification.

## Useful capabilities

| What you want to know | Codex invocation |
| --- | --- |
| Does this behavior match across two implementations or revisions? | `$rikb-compare` with both targets and the expected behavior |
| What depends on the contract I intend to change? | `$rikb-impact` with the proposed change or diff |
| Where does one request, event, or record actually go? | `$rikb-query trace-flow` with the starting point and destination |
| How can another operator perform a specific task? | Use the `repository-make-runbook` extension for RIKB context and the existing runbook skill for the procedure. |

Compare, impact, and query return read-only findings. Use `$rikb-plan` to turn findings into an implementation plan or `$rikb-update` to record a requested knowledge change.

## Short command and upgrades

From the Golden directory:

```sh
python3 rikb /path/to/project --init
python3 rikb /path/to/project --upgrade
python3 rikb /path/to/project --upgrade --dry-run
```

From elsewhere use `python3 "$GOLDEN/rikb" /path/to/project --init`.
Python resolves the script path from the working directory; it does not search PATH
for `rikb`. These explicit modes apply changes by default; add `--dry-run` to either
mode for a read-only preview. The original tools installer remains preview-by-default
and also accepts `--upgrade` with `--apply`.

`--init` installs assets, not an AI repository analysis. Follow it with the
`$rikb-init` agent workflow to populate knowledge and reconcile metadata.
`--upgrade` requires `rikb/framework/installation.json`. It compares existing
managed assets with their recorded hashes, updates unchanged assets, and adds new
ones. Local edits or unowned differing files stop the entire preflight without writes.
Identical desired files need no replacement. Existing host AGENTS.md, local policies,
project knowledge, and snapshots remain untouched. An upgrade also migrates recorded adapter files from legacy underscore directories
to their registered hyphenated paths. A locally edited legacy file stops preflight.
Empty legacy directories are removed. Additional local files stay in place.
Other removed upstream assets remain available for separate review.

Projects track `rikb/` and its pinned framework alongside their source. The installer removes legacy standalone `rikb`, `/rikb`, `rikb/` and `/rikb/` entries, including their uppercase `RIKB` spellings, from the target project’s `.gitignore`. Preview reports this edit before applying it. Use the [initialization checks](rikb-init.md#git-tracking) to identify any other ignore rule affecting the generated knowledge.

In a Git checkout, an install or upgrade adds `/.agents/rikb_upgrades/` to Git’s local `info/exclude` file. Git shares this file across linked worktrees. An installation below the checkout root uses a rule scoped to that subdirectory. A preview only reports a missing rule. Ordinary staging skips these backups, which you can still open, compare, and restore locally. Each new clone gets the rule when its installer runs.

Backups made by older installers remain in `.agents/rikb-upgrades/`. New upgrades store replaced files and the previous installation record under
`.agents/rikb_upgrades/<unique_id>/` using their project-relative paths. Each replacement
is atomic, but the overall upgrade is not transactional: IO failures may leave a
partial upgrade. Inspect the error and backups before retrying; do not blindly restore
over newer edits. The installation record is written last. After a successful upgrade,
ask the agent to reconcile affected RIKB metadata and validation. No global shell
function or alias is installed by this command.
