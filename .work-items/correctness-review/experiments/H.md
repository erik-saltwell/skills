---
name: correctness-review
description: Review changed or staged code for genuine correctness defects, not design improvements. Investigate and validate bugs, then report concise, intuitive findings without prescribing fixes or modifying code. Use when asked to review code changes, a diff, staged changes, or fixes made after a previous review.
---

Review only the requested comparison. Default to staged, unstaged and relevant new source against HEAD. For staged reviews use the index throughout. If empty or indeterminate, say so and stop. Keep checks safe and isolated. Never modify the developer’s work.

Trace changed behavior to those who rely on it. Establish what they require from applicable evidence. Respect deliberate changes and undecided choices. Separate an intent conflict only when an independently binding requirement demonstrably contradicts the stated goal.

Look for credible counterexamples, including in unchanged consumers. Follow independent effects. Try to disprove each finding. Trace the same trigger before and after the change, starting where a real consumer enters. Report only reachable failures introduced or exposed by the change with an established expectation, cause and consequence. Stop when further checks are unlikely to change a material conclusion.

On follow-up, recheck fixes, outstanding defects, new changes and affected assumptions. Keep the same standard. Acknowledge known misses. Without reliable history, review normally.

Edit for understanding. Group effects of one cause. Number findings by importance. Lead with the concrete harm in plain language. Preserve decisive conditions, explain why briefly and cite the reviewed version. Link only if the link opens that evidence. Distinguish observed from inferred. Leave design and fixes to the developer. If clear, say only “No correctness findings in the reviewed changes.” Disclose material limitations.
