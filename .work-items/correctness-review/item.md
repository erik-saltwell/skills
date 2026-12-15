---
name: "Create correctness-review skill"
status: complete
---

# Create correctness-review skill

Help developers discover and understand genuine defects in changed or staged code while retaining ownership of design and resolution.

The [deployed skill](../../skills/development/correctness-review/SKILL.md) uses [candidate H](experiments/H.md) unchanged. The [experiment report](evaluations.md) explains the recommendation. The [evidence record](experiments/README.md) maps the 50 completed sessions to their prompts, inputs and results.

The skill passed validation. The installer produced standalone copies for Claude Code, Codex and Gemini CLI (shared), and Antigravity. Verified the skill text, picker metadata and ownership marker in all three locations. A fresh Codex skill listing showed one enabled user skill. Discovery in the other clients remains unverified.

This work item closed after deployment. The [evaluation](evaluations.md#assessment-against-the-approved-rubric) found that the skill respected deliberate changes and caught regressions across components. Developer comprehension, effort and voluntary reuse remain unassessed. The developer will open a separate work item for [feedback from ordinary use](plan.md#phase-3--decide-what-travels-beyond-the-examples).

The [approved rubric](intent.md#quality-rubric) covers intent fidelity and recall. Convergence and execution efficiency remain proposed lenses.

Research covers [intent fidelity](idea.md), [recall](recall.md), [convergence](convergence.md) and [execution efficiency](execution-efficiency.md). See also the [brief](skill_brief.md), [initial proposal](INITIIAL_SKILL.md) and [communication research](borrowing-brilliance-report.md).
