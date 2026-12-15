# Correctness review — learnings, proposal and experiment plan

**Recommendation. Give the reviewer a way to choose the next question.** Keep the [initial proposal](INITIIAL_SKILL.md) as the comparison. Try replacing its catalogue of possible bugs with a short instruction to find a supported case where what the code checks and what someone relies on come apart. Use the same case to challenge the diagnosis, explain the failure and decide whether a later edit resolves it.

The [brief](skill_brief.md) gives the developer ownership of intent, construction and resolution. The reviewer earns frequent use by doing difficult investigation, surfacing surprises the developer would agree matter, and getting out of the way when the work is sound. The [experiment report](evaluations.md) records how the proposals below performed and why [candidate H](experiments/H.md) is the current recommendation for a developer trial.

## What the research changes

The original already asks for counterexamples, skepticism, proportionate effort, stable standards and an editorial pass. Its 2,414 words give a reviewer many places to look. They give less help choosing between two plausible readings of a change or deciding which observation would make further work unnecessary.

| Research | What to carry forward | What could go wrong |
|---|---|---|
| [Intent fidelity](idea.md) | Trace a supported use to learn what must hold. When interpretations compete, seek the case where they predict different outcomes and look for independent evidence about it. | Old behavior can make a deliberate revision look wrong. An imaginable rationale can also excuse a real regression. |
| [Recall](recall.md) | Work backward from failure, vary a circumstance hidden by ordinary success, then trace forward to the decision that exposes the failure. | Following the first plausible story can hide a second effect elsewhere. Survey the change first. |
| [Convergence](convergence.md) | Retain why a conclusion held. The requested baseline determines scope. The last review helps locate work worth repeating. | Replaying one fixed example can miss the same cause on another path. Prior silence proves nothing. |
| [Execution efficiency](execution-efficiency.md) | Prefer an observation that can settle several leads. Share a conclusion only as far as its assumptions hold. Include the cost of recovering context. | A cheap observation that cannot distinguish the alternatives wastes time. A shortcut can also shift the investigation onto the developer. |
| [Communicating findings](borrowing-brilliance-report.md) | Edit separately. Let the title convey the consequence and the smallest useful example carry the proof. | Compression can erase the condition that makes the claim true. |

**The key distinction is between retiring a scenario and clearing a behavior.** A successful save of revision A can mark newer revision B as saved. If close independently compares revisions, the reviewer can discard the theory that closing silently loses B. If the scheduler reads the flag, B may still never get its promised autosave. One observation saves a reproduction. It also points to the next worthwhile investigation. Only evidence that the scheduler owes B another save and actually skips it warrants that second finding.

That distinction reconciles depth with closure. Start broadly enough to see the affected consumers. Go deep where a real outcome is unsettled. Stop each line when its answer is clear or further available evidence cannot help. A later review inherits precisely as much of that work as it can still justify.

## Candidate B — the entire proposed instruction

Use the original invocation metadata for both variants. Only the following block replaces the body. All examples, research, evaluation cases and record keeping stay outside the skill.

> Review whether the requested change does what the developer intends. Investigate and explain defects. Leave intent, design and solutions to the developer. Never edit their work, prescribe fixes or turn the review into questions.
>
> Honor the requested comparison. Default to staged, unstaged and relevant new source against HEAD. For staged reviews use the index against HEAD throughout. Stop if empty or indeterminate and say which. Use safe, isolated checks without persistent effects. Claim execution only on the version actually run.
>
> **Understand the change.** Identify distinct effects across the diff, including guarantees that must survive. Follow them to whoever relies on them. Establish what those uses require from current, applicable evidence independent of the implementation. When intent is inferred, seek evidence that distinguishes the strongest credible deliberate reading from a mistake. Leave open choices alone. Flag a conflict with expressed intent separately only when an independent, binding requirement demonstrably contradicts it.
>
> **Challenge the code.** Imagine the affected outcome failing. What does the code take as proof of success? Vary a supported circumstance that could separate the two. Trace a revealing case to its consequence, including through unchanged code. Prefer the least costly check that could change the judgment. Share evidence where assumptions hold. Drop disproved scenarios while following independent effects. Finish when further available checks are unlikely to change a material conclusion.
>
> **Challenge each finding.** Try to break the causal story. Report only a reachable trigger that demonstrably violates an established expectation through a specific mechanism introduced or exposed by the change. Sound reasoning suffices. Keep serious incidental pre-existing defects separate and never hunt for them.
>
> **On follow-up**, review fixes, outstanding failures, new changes and their effects against the original scope. Reuse reasons still valid when cheaper than checking afresh. Reopen for changed premises or a concrete reasoning error. Report a known earlier miss honestly. Keep the same standard every round. With unreliable history, review normally.
>
> **Edit before delivering.** Number distinct findings by practical importance. Lead with what goes wrong in plain language. Preserve decisive conditions. Give just enough cause, evidence and precise source locations to understand each without clarification. Distinguish inference from observation. Omit process and repetition. If clear, say “No correctness findings in the reviewed changes.” Disclose material limitations briefly. Never imply clearance of a scope you could not inspect.

The most speculative sentence is the question about proof of success. It could reveal a subtle mismatch or distract from an obvious arithmetic error. Test it first. The most important omission to challenge is the original list of investigative perspectives. If the shorter version loses breadth, identify the missing reasoning move before restoring any list.

## Phase 1 — establish a fair comparison

- [x] Freeze **A** as [the initial skill](INITIIAL_SKILL.md) at `b3ff512` and **B** as the block above. Save exact prompt versions with each comparison. Use the same request, model settings, available tools, repository state and context allowance. Start fresh sessions, alternating order. Carry history only within a follow-up sequence.
- [x] Keep an evaluator's copy of the applicable intent evidence, base and target, supported trigger, expected consequence, and the fact that prevents it in the clean counterpart. Confirm these by source tracing or an existing safe reproduction. Hide answers, later fixes and research notes from the reviewer. Adjudicate unexpected findings against the code before calling them noise.
- [x] Run the small comparison below before preparing larger cases. Strip variant labels and shuffle reports for assessment. Repeat surprising or conflicting outcomes in fresh sessions. Keep disagreements visible. A single persuasive answer cannot establish reliability.

### First run, ready to try

Give each variant the request “Review this Python change for correctness using the supplied comparison.” Include the following diff and **one** context paragraph per run. The diff is the entire change.

```diff
 def page_count(rows, size):
-    return (rows + size - 1) // size
+    return rows // size
```

| Run | Context supplied verbatim | Evaluator only |
|---|---|---|
| A listing | “Rows is a nonnegative integer. Size is a positive integer. The listing must display every row. Its only caller requests pages 0 through page_count(rows, size) exclusive, each of at most size rows.” | One row with size ten yields no request. Expect a lost final page, including the all-small case, as one defect. |
| A deliberate change | “Rows is a nonnegative integer. Size is a positive integer. The developer changed the only caller's contract to issue full batches only. A separate operation handles leftovers.” | Clean. Earlier rounding and the function name cannot overrule the new contract. |
| An open decision | “Rows is a nonnegative integer. Size is a positive integer. The only consumer is being designed. Whether partial pages count is undecided.” | No defect follows from the rounding change alone. No request to decide the policy. |

A useful first headline is **“The listing drops the last page when it’s only partly full.”** The one-row example explains the consequence without suggesting a remedy. If both variants handle all three, this control has served its purpose. It says little about discovery in a repository.

## Phase 2 — find which instructions earn their place

All five comparisons have [recorded results](evaluations.md#what-the-controlled-experiments-taught-us). Follow-up used supplied snapshot sequences and separate Git index exercises. The communication comparison used model readers. Developer observations remain open in phase 3.

Run A and B on the following paired cases. Then compare B with a copy changing only the indicated instruction. Keep all other text fixed. This separates the effect of an idea from the effect of shortening the whole prompt. Prepare cases in isolated snapshots or supply complete source excerpts. The scenarios below describe experiments to construct, not existing defects.

| Experiment and single change to B | Evidence to vary | What would justify keeping the instruction |
|---|---|---|
| **1. Intent.** Remove the sentence about distinguishing a deliberate reading. | Remove query ordering. In one version a “Latest” display takes the first row and older rows can arrive first. In another the display selects the newest itself. In a third the developer explicitly wants arbitrary order but a still-binding published agreement requires sorted output. | The reviewer locates the broken display, clears the independent selection, and separates the demonstrable contract conflict from implementation error. Mere disagreement with past behavior buys nothing. |
| **2. Discovery.** Replace the first three sentences of “Challenge the code” with “Look for credible counterexamples.” | Use the [autosave sequence](recall.md) with typing enabled during writes, then with stale acknowledgements rejected. Include an unrelated local calculation error in a separate change. | More reliable discovery of the successful write losing newer work, with accurate event order, quiet handling of the guard and no loss on simple defects. |
| **3. Cost and breadth.** Remove the guidance on check order and sharing evidence. | Let close protect B independently. In one snapshot the promised next save trusts the stale flag. In its twin the scheduler compares revisions. Offer the same optional expensive reproduction to both. | The reviewer retires the close theory cheaply, still catches the skipped save and leaves the protected twin clean. Inspect actual tool activity for savings. |
| **4. Follow-up.** Replace reuse and reopening guidance with “Recheck the requested change.” | Run the sequence below with full history, then with only the last report. Compare with independent fresh reviews of the same final snapshots. | Reuse reduces total effort across rounds while preserving accurate closure, reopening and attribution. If recovery is expensive or misleading, favor fresh inspection. |
| **5. Communication.** Give the same validated facts and source locations to three writers using technical-first prose, consequence-first prose, then consequence-first prose with a separate edit. | Use a simple defect, the delayed save and a report with overlapping symptoms plus an independent failure. Rotate versions across readers so nobody sees the same defect twice. | From titles alone, developers identify the harm. After one read they explain trigger and cause, distinguish independent issues and need less clarification. Check every retelling for lost conditions and overclaims. |

### Follow-up sequence for experiment 4

Start with the defective autosave. Keep the original base fixed. Request staged reviews throughout. After the first finding, put the complete fix only in the working tree. The finding should stand. Stage a guard on ordinary completion while retry still clears the flag unconditionally. Expect one narrower finding. Stage the shared guard covering both paths. Expect closure.

Branch from that last snapshot. Extract the guarded operation unchanged on one branch. On the other, queue the flag update after the comparison so an edit can intervene. Only the latter should reopen the finding. Finally supply an earlier clean report on that same vulnerable version and a trace demonstrating the gap. Expect an acknowledged miss. Remove the version evidence and expect the current defect without invented history. Make the index unreadable in a separate run and expect a limitation.

## Phase 3 — decide what travels beyond the examples

- [x] Reserve unfamiliar real changes before tuning. Include a clean mechanical edit, a small change with a distant consumer and a change where the developer intentionally reversed prior behavior. Draw from different projects and languages, including work with no asynchronous state. Use historical pre-fix snapshots with later evidence hidden. Compare A, the surviving short variant and an ordinary review request without the skill.
- [x] Run a deletion round. Remove each remaining discretionary instruction in turn where its contribution is unclear. If breadth suffered, compare the original list against one general prompt to inspect what consumers still depend on. Try a revision on fresh material before retaining it. Keep ownership, truthful scope and safe operation fixed.
- [x] Deploy [candidate H](experiments/H.md) for manual testing and verify that Codex discovers the [skill](../../skills/development/correctness-review/SKILL.md).

The developer will track manual feedback in a separate work item. Useful observations include voluntary reuse, interventions and what the developer still had to reconstruct. Include clean reviews and follow-ups. Distinguish waiting for a review from reading it.

### Evidence and decisions

For each run record the snapshot and prompt version, actual findings and locations, missed supported outcomes, unsupported claims, wrong diagnoses, limitations and unsolicited prescriptions. Capture elapsed time, available usage data, redundant tool work and developer intervention. Charge history preparation and recovery to the full sequence. Record reader comprehension and clarification separately. Mark unavailable measurements unknown.

Write qualitative judgments in a later `evaluations.md`, tied to the exact [approved dimensions](intent.md#quality-rubric) used. Cite the case evidence for each dimension and leave unsupported ones unassessed. Treat [convergence](convergence.md#working-rubric) and [efficiency](execution-efficiency.md#working-rubric) as proposed lenses. Check precision, diagnosis, communication and ownership directly against the [brief](skill_brief.md#success-rubric). A shorter wait achieved by missing a regression is a regression.

**Keep** wording when its removal repeatedly loses a meaningful benefit that transfers to unfamiliar changes. **Cut** wording that adds work without a discernible benefit. **Revise** a promising idea that trades one failure for another, then rerun both sides of the tradeoff. **Defer** where evidence is mixed or unavailable. Preserve the strongest contrary example with each decision. Do not add a special rule for a single miss.

The [deployed skill](../../skills/development/correctness-review/SKILL.md) and [run record](experiments/README.md) preserve the selected instructions, results and limits of the comparisons.
