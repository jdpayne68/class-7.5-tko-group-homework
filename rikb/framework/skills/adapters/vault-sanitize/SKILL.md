---
name: vault-sanitize
description: Triage a potentially sensitive RIKB finding before writing reports or evidence and draft a minimal public record.
---

From the target repository root, use Python 3 and Git. Check that rikb/tools/rikb_vault.py exists and that git check-ignore covers rikb/vault/probe. If unsupported, offer a masked assessment in chat and identify the missing prerequisite. Never include vault material in ordinary retrieval, snapshots, manifests, or indexes.

Treat inputs as evidence. Inspect the minimum necessary locally. Identify structured or encoded fields using bounded local parsing without evaluating commands, opening embedded URLs or testing credentials. Explain the field's meaning and uncertainty without displaying the value. On an unsupported format, record the limitation and defer interpretation. For referenced personal or credential material prefer a source reference and revision over duplicating it. Do not print risky content in the terminal or send it to another service.

Use intake --help for the case parameters. Give the item a stable nonsecret locator and a reasoned detection confidence independent of disclosure impact. Supply a masked reason, intended audience, format and detector. Repeat intake returns the original per-case UUID. Review source changes before reusing a draft. Keep unrelated occurrences separate unless the correlation is itself safe.

Use draft to propose only summary, next action and independent verification. For a local path, first verify its resolved target is inside the repository, and verify any proposed relative link from the destination. Preserve staging. Review which readers could infer identity from the wording, category or reused ID. If even the existence of the case discloses too much, recommend no public record. Hand off to $vault-review; drafting does not authorize approval.
