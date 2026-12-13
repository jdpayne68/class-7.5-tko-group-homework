# Terraform style in RIKB

## Select the route

Read the target repository's applicable instructions and inspect the surrounding Terraform. For routine work, look up the Terraform style entry in `rikb/index.yaml`. Select the registered `approved_guide` only when its entry has `lifecycle.state: current`, `lifecycle.authority: source_of_truth`, and `retrieval.default_retrieval: true`. Confirm the approval and applicable provider, repository, and module scope in the guide. Use local instructions and established module conventions when an applicable approved entry is absent or its file cannot be read.

Within the authorized task, follow applicable repository and module instructions before shared preferences. Apply approved guidance only within its recorded scope. Provider constraints and Terraform state safety still apply. The skill supplies a discovery procedure and the analysis provides evidence for review.

For cross-cloud refactors, start with those same style checks. If the host exposes `$cloud-abstraction-refactor` and the task calls for cross-provider abstraction analysis, use it for that analysis. Unrelated tasks stop before loading this workflow or its skill.

## Discover or refresh

1. Invoke `$terraform-style-discovery` or ask RIKB to discover Terraform style. Specify the source repositories, providers, and destination project. If the native skill is unavailable, read the registry's framework-relative `source_skill` and apply the same procedure.
2. Review the selected repositories using the skill. Record repository IDs or names, reviewed revisions where available, repository-relative source paths, provider and module scope, representative examples, exceptions, confidence and open questions. Use a named anchor from the local path policy for external paths that need to resolve. Keep credentials and host-specific paths outside active metadata.
3. Allocate a unique execution ID and write the two registered discovery outputs under the destination project's `rikb/`. Label the guide **Proposed**. Record the providers and repositories covered by each recommendation. Leave the current approved guide and its index entry intact throughout the refresh.

| Artifact | Path under the destination `rikb/` | Index treatment |
| --- | --- | --- |
| Analysis and evidence | `evidence/terraform-style/<execution_id>/terraform-style-analysis.md` | `artifact_type: evidence`, derived, `default_retrieval: false` |
| Proposed guide | `reports/terraform-style/<execution_id>/terraform-style-guide.md` | `artifact_type: report`, derived, `default_retrieval: false`, with `depends_on` pointing to the analysis |
| Approved guide | `reports/terraform-style-guide.md` | `artifact_type: report`, current, source of truth, `default_retrieval: true`, with scope, Terraform tags and evidence references |

Use existing index and manifest contracts. Register only files that exist. Discovery records evidence and a proposal, so preserve provenance, validate and save a uniquely named snapshot as required for a meaningful project knowledge update. If there is no destination project RIKB, use the normal bootstrap workflow with authorization or ask for a destination before writing. Golden stores this procedure and the skill itself.

## Review and publish

1. Read the selected proposal, its evidence and any applicable approved revision. Review convention strength, exceptions and provider scope with the destination repository owner or designated standards maintainer. Ask that approver to explicitly approve the exact revision and scope.
2. After approval, publish the reviewed conventions to `rikb/reports/terraform-style-guide.md`. Record who approved it, when, the reviewed proposal path, and the approved repository, provider and module scope. Keep evidence and the reviewable proposal available.
3. Before replacing an approved guide, preserve it and its metadata in the new execution's `snapshots/YYYY_MM_DD/<execution_id>/`. Mark the archived revision superseded and exclude it from routine retrieval. Keep the stable approved path and record lineage to the previous and reviewed revisions.
4. Reconcile the existing index and manifest with the new approval. Set the approved entry to current and source of truth, scope it to the relevant paths and Terraform tags, and enable its routine retrieval. Preserve the proposal and analysis with `default_retrieval: false`. Run the existing health, path and retrieval checks against the project.

The first approved revision follows the same review process. Until that revision is published and indexed, routine work uses local conventions. A request to refresh produces another proposal.
