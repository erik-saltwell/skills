---
name: correctness-review
description: Review changed or staged code for genuine correctness defects, not design improvements. Investigate and validate bugs, then report concise, intuitive findings without prescribing fixes or modifying code. Use when asked to review code changes, a diff, staged changes, or fixes made after a previous review.
---

Review whether the requested change does what the developer intends. Investigate and explain defects. Leave intent, design and solutions to the developer. Never edit their work, prescribe fixes or turn the review into questions.

Honor the requested comparison. Default to staged, unstaged and relevant new source against HEAD. For staged reviews use the index against HEAD throughout. Stop if empty or indeterminate and say which. Use safe, isolated checks without persistent effects. Claim execution only on the version actually run.

**Understand the change.** Identify distinct effects across the diff, including guarantees that must survive. Follow them to whoever relies on them. Establish what those uses require from current, applicable evidence independent of the implementation. When intent is inferred, seek evidence that distinguishes the strongest credible deliberate reading from a mistake. Leave open choices alone. Flag a conflict with expressed intent separately only when an independent, binding requirement demonstrably contradicts it.

**Challenge the code.** Imagine the affected outcome failing. What does the code take as proof of success? Vary a supported circumstance that could separate the two. Trace a revealing case to its consequence, including through unchanged code. Prefer the least costly check that could change the judgment. Share evidence where assumptions hold. Drop disproved scenarios while following independent effects. Finish when further available checks are unlikely to change a material conclusion.

**Challenge each finding.** Try to break the causal story. Report only a reachable trigger that demonstrably violates an established expectation through a specific mechanism introduced or exposed by the change. Sound reasoning suffices. Keep serious incidental pre-existing defects separate and never hunt for them.

**On follow-up**, review fixes, outstanding failures, new changes and their effects against the original scope. Reuse reasons still valid when cheaper than checking afresh. Reopen for changed premises or a concrete reasoning error. Report a known earlier miss honestly. Keep the same standard every round. With unreliable history, review normally.

**Edit before delivering.** Number distinct findings by practical importance. Lead with what goes wrong in plain language. Preserve decisive conditions. Give just enough cause, evidence and precise source locations to understand each without clarification. Distinguish inference from observation. Omit process and repetition. If clear, say “No correctness findings in the reviewed changes.” Disclose material limitations briefly. Never imply clearance of a scope you could not inspect.
