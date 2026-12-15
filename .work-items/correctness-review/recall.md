# Recall in correctness review

**Which two things have to agree for this change to work, and when could they come apart?** A save can succeed while the document on screen still contains unsaved edits. A reviewer who checks only whether the save succeeded can miss the loss of those edits.

This is a proposed way to apply the [approved recall rubric](intent.md#recall) to the [initial review skill](INITIIAL_SKILL.md). The [intent fidelity work](idea.md) establishes which outcomes matter and who owns those decisions. Here the question is how to discover a failure of an established outcome, including one the developer never anticipated. The research supports the mechanisms in their original settings. Their value in AI code review remains untested.

## What seems worth borrowing

The initial skill already asks for credible counterexamples, attention to interactions and skepticism toward findings. The missing guidance is how to choose a revealing example when the code looks right. Three ideas seem especially useful.

1. **Work backward from a failed outcome.** For each materially affected behavior, consider what failure would look like to someone relying on it. Then identify the fact the changed code uses to decide that the outcome was achieved. The gap between the two often suggests a specific case to investigate. Include guarantees that should survive the change.
2. **Change one circumstance that the ordinary case hides.** Find a supported situation where that fact and the required outcome could differ. A second edit during a save, two people sharing a name, or a response arriving after cancellation can expose an assumption that ordinary examples silently satisfy. Keep the rest of the example ordinary. Follow the actual implementation forward to see whether the situation is reachable.
3. **Follow an unsettled consequence to a decision.** A function can return before the effect of its work is known. Follow a pending operation to the point where another part of the system acts on its result. Stop once the guarantee is demonstrably broken, protected, or beyond what the available evidence can establish. A concrete violation can be sufficient even if later recovery is possible.

Use these selectively within the existing investigation. A plainly wrong calculation needs no elaborate scenario. A single example can expose several interactions without separate passes for each field or rubric dimension.

## Worked example — a successful save loses work

Suppose an editor lets users type during autosave. Closing a document warns about unsaved edits. A change replaces a comparison against the saved revision with a flag that clears when a save succeeds. The close handler is unchanged.

**Start with the person closing the editor.** They rely on the warning whenever their current edits would otherwise be discarded. The new flag treats a successful save as evidence that everything currently visible has been saved. Those statements agree whenever nobody types during a save.

| Event | What is on screen | What is durable | What the editor believes |
|---|---|---|---|
| Autosave takes a snapshot | A | Earlier text | Unsaved |
| The user adds a line | B | Earlier text | Unsaved |
| The save of A succeeds | B | A | Saved |
| The user closes before the next save | Document closes | A | No warning needed |

The key move is to keep the save successful. Simulating a failed write would exercise error handling and could miss the defect entirely. The reviewer gets an independent perspective by asking which revision the acknowledgement covers. No guess about the developer's thought process is needed.

**Try to invalidate the sequence.** Verify that the write captures A, editing remains possible, the acknowledgement can clear the flag for B, and closing can discard B. Check whether close waits for another write or recovery restores B. Compare the same sequence against the review baseline to establish what changed. These are claims to verify in the requested snapshot, including when that snapshot is the Git index.

If the sequence holds and the old revision check preserved the warning, the entire finding might read as follows.

> **Closing just after autosave can discard edits made during the save.** When the earlier revision finishes saving, the editor marks the current revision as saved. Closing before the next save skips the warning and discards the newer edits.

If a caller rejects stale acknowledgements before they reach the flag, the sequence breaks. Drop the candidate. If closing reliably persists B, the data-loss claim fails. A misleading saved indicator would need its own evidence of a consequential violation. The effort spent investigating creates no obligation to report anything.

## What each field contributed

### Goal-oriented requirements engineering — find the assumption

In [Axel van Lamsweerde's obstacle analysis slides, 69–70](https://objectiver.com/fileadmin/download/documents/presentations/KaosCEE-AvL.pdf#page=35), a train control goal depends on computing, sending, receiving and executing a command. Timely transmission can still leave the intended train without the command if it went to the wrong train.

Borrow the step of separating a goal from the conditions relied on to achieve it. Look for a way one condition can fail while the others hold. In the editor, the write succeeds for the wrong revision relative to the close decision. Building a complete tree of obstacles would invite unsupported possibilities. Follow the dependencies implicated by the change.

### Formal verification — specify when a guarantee must hold

In [Hillel Wayne's TLA+ transfer example](https://old.learntla.com/introduction/example/), a model checker finds that the sum of two balances changes between a debit and a credit. Modeling the transfer as one atomic step removes that intermediate state from the model.

Borrow the concrete sequence of states and the question of who can observe them. A temporary discrepancy inside a transaction may be harmless to a reader who can only see committed data. Conversely, treating a whole function as indivisible can hide a real interruption. Verify the actual boundaries. A hand-traced example can demonstrate a failure but cannot establish all possible executions are safe.

### Aviation accident investigation — reconstruct who was doing what

The [NTSB investigation of Asiana Airlines flight 214](https://www.ntsb.gov/investigations/pages/dca13ma120.aspx) reconstructed a transition into HOLD mode, in which the autothrottle no longer controlled airspeed. The crew did not notice the transition. At one point the speed was appropriate even as it was declining rapidly. This was one part of a multifactor accident.

When responsibility changes hands, identify which component actually maintains the guarantee after the transition. For example, if cancellation removes a worker from a registry, who still waits for it before shutdown releases its resources? A correct-looking snapshot can conceal a lost responsibility. Only pursue this when the software depends on that responsibility continuing.

### Medical diagnosis — notice what an explanation leaves out

[Mamede and Schmidt's deliberate reflection exercise](https://pure.eur.nl/files/92634355/Medical_Education_2022_Mamede_Deliberate_reflection_and_clinical_reasoning_Founding_ideas_and_empirical_findings.pdf#page=5) asks which observations contradict a diagnosis and which expected observations are missing. In [one experiment with residents](https://pubmed.ncbi.nlm.nih.gov/18412886/), reflection improved accuracy on complex cases and showed no benefit on simple ones.

Apply this to a reassuring explanation as well as a suspected bug. If a newer edit really stays protected, what would prevent an older acknowledgement from clearing its flag? Look for that protection wherever the decision is made. Its absence in the diff is a lead. Only the reachable behavior establishes the defect. Reserve this extra scrutiny for cases where a material fact remains unexplained.

### Chess analysis — extend only the unsettled line

[Quiescence search in chess engines](https://chessprogramming.org/Quiescence_Search) addresses the risk of evaluating a position just after a queen takes a pawn, before the opponent can take the queen. The engine selectively examines tactical continuations. Even this narrower search can grow expensive.

Borrow the reason to continue. The save callback returns successfully, but the close handler will act on the flag it set. Follow that dependency. Once the relevant outcome is settled, unrelated future actions add little. Unlike legal chess moves, possible software events need evidence that the operating conditions support them.

### Investigative journalism — verify that records describe the same thing

In [ICIJ's Offshore Leaks China investigation](https://www.icij.org/inside-icij/2014/01/how-we-did-offshore-leaks-china/), variations in spelling complicated name matching. Reporters used addresses and identification numbers to corroborate identities and dropped uncertain matches.

For changes involving identity, compare what independent records actually identify. A document ID can match while the revision differs. The reverse also matters. If an import switches from customer ID to email, try two supported customers with one address or one customer whose address changed. Check whether a real merge or split follows. A similar name, a different key, or two records copied from the same source cannot settle identity alone.

## Where to stop

The strongest combination is obstacle analysis to choose a case, a concrete trace to check it, and selective continuation to establish the consequence. The other fields supply targeted questions for handoffs, unexplained evidence and identity. Six mandatory passes would undermine routine use.

- Continue while a specific unanswered question could change a consequential conclusion and there is a credible way to answer it.
- Drop a disproved scenario. If evidence runs out, omit the unsupported claim and disclose only a material limitation. Keep independent leads tied to the change in scope.
- On follow-up, revisit conclusions affected by edits or new evidence. Resolving the last finding supplies no reason to widen the search. A clean review is a successful outcome.

This approach could still miss a behavior if the reviewer starts from the same narrow picture as the author. Looking at an affected consumer gives the reviewer an independent starting point. Whether that is enough, and how reliably a reviewer recognizes when further investigation has little value, remain open.

## Next exploration

**Convergence** comes next. How can a reviewer retain what was learned, recognize when a fix invalidates an earlier conclusion, and finish without creating pressure for another finding? Execution efficiency follows.
