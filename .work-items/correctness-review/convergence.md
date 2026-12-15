# Convergence in correctness review

**What would change the verdict?** On a follow-up, the reviewer should be able to answer that question about a particular behavior. “The save callback now runs on a different thread” gives a reason to reconsider the order of events. “I have another chance to look” tells us nothing about the code.

The [brief](skill_brief.md) asks for reviews that help a developer finish. The [initial skill](INITIIAL_SKILL.md#follow-up-reviews) already calls for stable standards, reuse of valid conclusions and honest reporting of earlier misses. The hard part is deciding what survives a revision. This report proposes a way to make that decision. The examples are illustrative and the transfer to AI review remains untested.

## Working rubric

Convergence describes how well successive reviews bring the developer's outstanding correctness questions to a justified close. These are my proposed dimensions for this investigation, separate from the [approved rubric](intent.md#quality-rubric).

| Dimension | What it values |
|---|---|
| **Continuity** | Preserving sound conclusions and recognizing the same unresolved defect across changes in wording, location or manifestation. |
| **Responsiveness** | Revising conclusions when behavior, intent, evidence or the reviewer's understanding materially changes. |
| **Scope discipline** | Keeping follow-up work connected to the requested change, including effects that reach unchanged code. |
| **Consistency of judgment** | Giving equivalent evidence and consequences the same weight regardless of the review round or how many findings remain. |
| **Justified closure** | Recognizing when the review has answered what it reasonably can, while distinguishing resolution from a material gap in knowledge. |

A reviewer can stay strictly in scope and still become more willing to report marginal concerns each round. A reviewer can also remember every prior finding and fail to recognize that an earlier dismissal was mistaken. These are distinct failures. Fewer findings or fewer rounds alone tell us little about either.

## What seems worth borrowing

**Retain the reason for a conclusion.** The useful thing to remember is a short causal statement such as “Closing protects newer edits because the warning reads a flag that only a matching save can clear.” That tells a later reviewer what could invalidate the conclusion. “Close handler reviewed” does not. Keep this reasoning in available review context. There is no need to produce a ledger for the developer.

**Keep two comparisons separate.** The requested baseline tells us which behavior belongs to the change. The last reviewed version tells us where to direct fresh attention. A defect can belong to the change even if the latest edit left it untouched. Conversely, a difference from the last review may simply restore the baseline. For a staged review, inspect the current index even when the working tree appears to fix the issue. If the earlier comparison cannot be reconstructed reliably, review the requested change normally and avoid claims about when a problem arose.

**Reconsider only what the evidence puts in doubt.** Revisit unresolved findings and investigate new behavior on its own merits. For prior conclusions, identify the particular fact that might now differ or the error in the earlier reasoning. Follow the effect as far as it changes what a consumer can observe. Where the relevant guarantee still holds for the same reasons, dependent conclusions can stand. Silence in a previous report supplies no evidence that a behavior was examined.

## Worked example — did the autosave fix hold?

In the [recall example](recall.md#worked-example--a-successful-save-loses-work), the user edits revision A into B while A is saving. Completion of A clears the unsaved flag. Closing before B is saved discards B without warning.

Suppose a revision now compares the saved revision with the current one before clearing the flag. Replay the old sequence. The comparison rejects A, so the warning survives. That settles the example. The underlying question is whether an older save can still leave newer edits unprotected.

The following are alternative follow-ups to that finding. Each depends on the stated facts being established in the relevant snapshot.

| Evidence available on follow-up | Judgment |
|---|---|
| Every completion uses the comparison. Revisions remain unique during the document's lifetime, and the comparison and flag update run together on the editor thread. Closing still reads the flag. | Close the finding. The specific reason an old save could hide newer edits is gone. A preference for a different design adds no work. |
| Ordinary saves use the comparison. A supported retry of the same write still enters the original unconditional completion path. | The finding remains open for retries. Give the narrower trigger once. A second title for the same unconditional update would exaggerate the remaining work. |
| The revision also makes saving asynchronous on close. Close now discards the buffer as soon as a write starts, even when the write later fails and no recovery copy exists. | The stale acknowledgement can be resolved while the new close behavior introduces a separate loss. Report the failed final write with its own evidence. |
| A later refactor moves the comparison into a helper. It receives the same values at the same point, and the result still governs the same update. | Reuse the conclusion about closing. A moved line alone gives no reason to reconsider every caller. |
| A later edit queues the flag update after the comparison. Editing can occur between them. | Reopen the conclusion. A can match at comparison time, then B can arrive before the queued update clears the flag. An unchanged close handler now acts on a false premise. |
| The earlier review assumed the comparison and update were indivisible. A trace now shows that the same queue gap existed in the first attempted fix. | Correct the earlier judgment. If the versions establish it, identify the miss. The date of discovery does not establish which edit introduced it. |

For the retry case, the entire follow-up finding might read as follows.

> **Closing after a retried autosave can still discard newer edits.** The normal completion checks which revision was saved. A successful retry still marks the document saved unconditionally, so closing can discard edits made during the retry without warning.

For the first case, if the rest of the requested review is clear, “No correctness defects found in the staged changes” is enough. If only the working tree contains the comparison, the staged defect remains. If the index cannot be inspected, say that the staged fix could not be verified. Neither a clean verdict nor a repeated accusation follows from missing evidence.

## What each field contributed

### Incremental compilation — stop propagating a change when its effect ends

The [Rust compiler's incremental compilation guide](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation-in-detail.html) describes how a dependency can be recomputed after an input changes and yield its previous result. Other computations that depend on that result may still be reused.

Borrow the distinction between a changed input and a changed result. Moving the comparison into a helper can leave the close decision intact. Moving the update across a scheduling boundary can change it even if the helper returns the same Boolean. A reviewer lacks the compiler's recorded dependency graph. Be explicit about which observable properties matter, including timing when relevant.

### Static analysis — recognize a recurring finding

[GitHub's SARIF documentation](https://docs.github.com/en/enterprise-cloud%40latest/code-security/reference/code-scanning/sarif-files/sarif-support) describes how fingerprints associate alerts across runs and how inconsistent paths can cause duplicates.

For a human-facing review, compare the violated guarantee and the cause. A remaining retry path can narrow an old finding. Two independent causes of lost edits deserve separate treatment even though both headlines could say “work is lost.” Locations help a developer navigate. They are weak evidence of whether the problem is the same.

### Scientific peer review — keep the author's claim fixed

In [eLife's 2017 account of consultative review](https://elifesciences.org/articles/32012), editors and referees consolidated essential revisions and tied requests for additional experiments to support for the manuscript's major conclusions.

Ask which established expectation a proposed follow-up finding bears on. A developer who protects unsaved edits has made no implied promise to provide version history. A newly stated requirement can change that judgment. The developer owns the intended behavior, and the reviewer has no editorial authority to demand additional features or a particular remedy.

### Auditing — distinguish a late discovery from a later event

[PCAOB AS 2905, paragraphs .03–.05](https://pcaobus.org/oversight/standards/auditing-standards/details/AS2905) separates continuing investigation after a report from responding to newly surfaced information. It considers reliability, whether the facts existed at the report date and whether knowing them would have affected the report.

Borrow the retrospective question. Would the earlier verdict have changed if the reviewer had understood this trace then? Check the earlier version before attributing a miss. A credible current defect remains reportable even when its history is uncertain. The analogy supplies no duty to monitor code between requests.

### Sailing protests — allow correction without a new event

The [World Sailing Judges Manual, F.8.1](https://www.racingrulesofsailing.org/manuals/2?section_id=29) allows a protest committee that recognizes a potentially significant error of its own to reconsider a decision even without additional evidence.

This closes a gap in a rule that requires new facts. A reviewer might reread the same callback and realize that scheduling a write was mistaken for completing it. That specific error warrants another look. A feeling that there must be something else does not. Leave behind the procedural hurdles of a formal appeal.

### Foraging theory — consider the value of the next observation

The [marginal value model described in Box 1 of Hills and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4410143/) considers when a forager should leave a resource patch as returns diminish and travel takes time.

Keep only the forward-looking question. Reading the retry callback could settle whether a supported path still clears the flag. Reading another unrelated handler because the review has been quiet offers no comparable reason to continue. Bugs have no known yield curve, and disproving a serious suspicion is valuable. A timer, a quota or a run of unsuccessful searches would be poor substitutes for judgment.

## Where to stop

The strongest combination is to track **why a conclusion held**, **what could overturn it**, and **whether another observation could settle the difference**. Use these questions internally during ordinary review.

- Finish examining the fixes, unresolved defects, new changes and their credible effects. A successful replay of yesterday's example alone cannot clear today's change.
- Pursue a remaining lead when it concerns a consequential outcome and an available check could materially change the judgment. Apply the [same finding criteria](INITIIAL_SKILL.md#4-validate-candidate-findings) every round.
- When the evidence disproves the concern, retire it. When a material question cannot be answered, state the limitation briefly. Avoid handing the developer a speculative defect or an open-ended investigation.
- When those obligations are settled, finish. The disappearance of the last finding creates no new obligation. A real earlier miss still deserves to be reported.

The main risk is misplaced confidence in a remembered explanation. A useful future comparison would give a reviewer two nearly identical revisions, one that merely extracts the helper and another that separates the check from the update. Can it leave the first alone and reopen the second for the right reason? A third case with the same code and a corrected reading of the queue would reveal whether the reviewer can admit a miss without demanding another edit first.

## Next exploration

**Execution efficiency** comes next. How much context is worth recovering to make a reliable follow-up cheaper than starting again, and when is a fresh review the more economical choice?
