---
name: repository-make-runbook
description: Write or update a human operator runbook for a specific task in a repository, such as installing, restoring, deploying, testing, or recovering a system. Trace the real entry points and give another operator reproducible steps, success checks, and a recovery path.
---

# Repository Make Runbook

Write for the person at the keyboard. By the end they should know where to start, what to run or click, how to tell the operation succeeded, and where to resume or stop if it failed. An architecture overview or a request to perform an operation is a different deliverable.

## Find the procedure

If the target project has a RIKB, use its index and retrieval policy to locate the existing runbook, the scripts that own the operation, and any relevant validation record. Check the current scripts before reusing recorded instructions.

1. Identify the repository, the operation, the reader's starting state and the observable end state. Use the user's stated environment and the repository's instructions. If materially different targets remain plausible, ask one focused question, such as whether the reader is setting up a fresh deployment or restoring an existing one.
2. Find the existing runbook, if any, and trace the entry point an operator actually uses. Follow scripts, tasks, manifests, configuration precedence, and tests only as far as needed to explain this operation. Inspect what wrappers do before running them, including any auto-approval, cleanup, or external calls. When prose and implementation disagree, verify the supported path and explain the discrepancy if it affects the reader.
3. Establish which facts travel with the repository and which the operator must discover. Give a read-only way to identify the target account, host, device, region, or workspace when choosing the wrong one would matter. Use named placeholders for environmental inputs and explain how to obtain them. Keep secrets out of examples and captured output. For host settings, use supplied evidence or inspect the selected host within the user's scope. Avoid treating an old identifier or a previously successful configuration as current.

## Write the runbook

- Update the guide that already owns this operation. For a new guide, follow the repository's documentation layout and naming, or use a descriptive Markdown filename when no convention exists. Link the owning script or configuration with repository-relative paths.
- Open with the outcome and starting conditions. Give the working directory and only the tools, permissions, inputs, and configuration the reader actually needs. Make placeholders clear before their first use. Say which shell, host, account, or console a step belongs to when the procedure crosses environments.
- Put actions in dependency order. If recovery needs a backup or a record of the current settings, capture and check it before the step that changes them. Use the project's supported commands and real flags. Keep command blocks copyable, separate expected output from input, and mark consequential steps immediately before the action. Explain when the reader should proceed, wait for readiness, or stop. Give alternate paths only when they change a decision the reader must make.
- Check the user-visible result with an observation specific to the task. A successful deploy command can still leave an application unable to serve a request. When paths can fail independently, give each a separate check. If persistence matters, distinguish checks performed immediately from checks after reopen or restart.
- For a likely or observed failure, give the symptom, the smallest useful check, and the supported retry, resume, or rollback point. Establish whether rerunning a step is safe from the implementation. If recovery is unknown or rollback is unavailable, state where to stop and what nonsecret evidence the operator should retain.
- Default to one human runbook. If the user asks for a companion prompt for another agent, derive it from the same procedure, with the same scope, rediscovery steps, success checks and open issues.

## Verify the handoff

Read the finished instructions from the operator's starting point. Resolve relative links from the document location. Check paths, flags, configuration selection, and placeholders against the repository. Where feasible, follow the written steps in a disposable checkout or fixture using safe local inputs, then check the result independently. If a retry is documented, exercise it when practical. Creating documentation alone gives no authority to deploy, destroy, publish, restart a real system, or change a live configuration.

Report what was exercised and where, what was verified by inspection, and what still requires an operator or target environment. Keep any failure visible even if a nearby check passes. Deliver the runbook path and the shortest useful account of its verification.
