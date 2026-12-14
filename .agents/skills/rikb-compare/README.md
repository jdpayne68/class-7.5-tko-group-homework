# RIKB Compare

Use `$rikb-compare` to find out whether two implementations deliver the same observable behavior. Name the baseline, the candidate, and the behavior you expect to match. They can be two labs, Git revisions, or recorded snapshots.

```text
$rikb-compare Compare sign-in for Falcon Command in the original and serverless labs. Treat the original as the baseline. Check MFA enrollment, session expiry, and refreshing a stale callback URL. Give me evidence from both sides for each verdict.
```

You get a side-by-side comparison with a verdict per behavior, the relevant sources, and a focused check for anything unresolved. A configuration match and a successful runtime test are reported separately. For revisions in Git, the comparison can inspect both versions without switching your checkout.

For comparisons by Git revision, the checkout must contain both revisions and the agent needs a way to read them. Two supplied source trees or snapshots also work. If one side is unavailable, findings identify which comparisons remain open.

[Skill instructions](SKILL.md)
