---
name: repository-make-runbook
description: Write or update an operator runbook for one repository task. Trace the supported entry point, reconcile operator notes with current behavior, and document how to verify the outcome and recover from a partial run.
---

# Repository Make Runbook

Write for the person who will perform the operation. Start with the state they inherit and end with an outcome they can independently observe. For a study guide assembled from a lab transcript, `auto-runbook` is the appropriate workflow. This skill works from repository evidence and can use operator notes when supplied.

## Establish the procedure

1. Identify the task, target environment, operator’s starting state, and success condition. Locate the guide that already owns it. Honor a request to revise only part of that guide. If a read-only check distinguishes likely starting states, give the operator that check and the path for each result. Ask one focused question when the target or intended outcome is still ambiguous.
2. Trace the command, script, task, or console action the operator actually uses. Check its working directory, inputs, configuration precedence, permissions, defaults, and validation logic. Follow wrappers far enough to discover automatic approval, external calls, and cleanup. If a project has a RIKB, use its index and retrieval policy to find the owning files and prior validation, then check the current implementation.
3. When notes are supplied, separate actions the operator took, results they expected, results they saw, and questions left open. Use the current entry point for copyable instructions. If an old flag, workaround, or failed attempt explains a decision, describe the symptom and its supported resolution at that step. Attribute observations to the run or environment that produced them. If behavior is still uncertain, identify the missing evidence and where the operator can check it.

## Write the operator’s path

- Open with the outcome and essential prerequisites. Before the first command, identify where to run it and how to obtain each named input. When choosing the wrong target would matter, give a read-only check of the account, host, region, or workspace. Use placeholders for secrets and sanitize sample output.
- Order actions by dependency. Group a long procedure into named phases when they help an operator navigate a branch, handoff, or resume point. A short read-only task may need just a command and an expected observation. Keep copyable input and illustrative output in separate, language-tagged blocks. Link the owning scripts and configuration relative to the guide.
- Put a consequential action next to its preconditions. If recovery depends on a backup, identity check, or captured setting, show how to verify it before changing anything. State what the operator should see before continuing and when to wait, stop, or take an alternate path.
- Verify the result the operator cares about, such as retrieving the restored record or opening the exported report. Give independent checks for independently failing paths. For several checkpoints, a small table can pair each check with its expected result and observed evidence. Label observations by environment, and explicitly mark checks still to run. A process exit code alone cannot establish a downstream result.
- For likely or recorded failures, connect the symptom to the smallest diagnostic check and a supported retry, resume, or rollback point. Check idempotency and partial writes before advising a rerun. When recovery is unknown, specify where to stop and which nonsecret evidence to keep. Distinguish temporary artifacts that can be removed after verification from backups, logs, or running resources the next operator still needs. Include cleanup only where the procedure creates something to clean up.
- Update the existing guide in place, or choose a descriptive Markdown file in the owning documentation directory. Follow its conventions. Produce a companion agent prompt only when requested and use the same targets, checks, and recovery decisions.

## Verify the handoff

Read from the stated starting directory. Resolve links from the guide, check flags and placeholders against source, and inspect scripts before invoking them. Where feasible, rehearse with safe inputs in a disposable checkout or fixture. Check the user-visible result independently. If persistence or a retry is part of the promise, exercise that path when practical. Preserve failures in the handoff even if another check passed.

Deliver the runbook path and distinguish what was rehearsed, what was confirmed by inspection, and what still needs the target environment. If the destination is read-only, provide copy-ready Markdown and the intended path. A documentation request authorizes writing the guide. Operating a live system requires separate authorization.
