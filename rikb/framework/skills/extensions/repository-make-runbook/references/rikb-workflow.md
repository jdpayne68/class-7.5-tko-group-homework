# Use project evidence for an operator runbook

Use this route when someone asks to write or update instructions for a human to perform a specific operation. A request to find an existing guide can be answered by linking the guide.

1. Resolve the target project and operation. Use the project's RIKB index and retrieval policy, when available, to locate the owning guide, implementation entry points, relevant decisions and evidence of prior validation. A project without an index can still use the procedure from its source files.
2. Open the current scripts, configuration and tests that govern those steps. Use prior evidence to identify checks or failure modes worth including. Attribute historical results to their revision or environment when that distinction affects the procedure.
3. Follow [the bundled skill](../SKILL.md) to write or update the operator guide and verify the handoff. Deliver it in the location that owns the procedure, or at the user's requested path. Identify checks exercised and checks the operator must still perform. A request for documentation authorizes the runbook edits. Performing the operation or refreshing the RIKB requires its own request.

The standalone `repository-make-runbook` package owns the operator guidance. Golden bundles its entry point for portable installations and owns this RIKB route. When updating the bundle, compare it with the maintained standalone skill. A local Codex installation of the standalone skill is optional.
