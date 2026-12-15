# Execution efficiency in correctness review

**Look first for the fact that would save the most unnecessary investigation.** Suppose an autosave callback appears able to erase the warning about newer edits. Before trying to reproduce a race, check what closing the document actually reads. If it compares the current revision with the last durable revision independently of the flag, even a perfect reproduction of the flag changing would leave the central question unanswered.

The [brief](skill_brief.md) asks for a review that developers will willingly run throughout ordinary development. The [initial proposal](INITIIAL_SKILL.md#4-validate-candidate-findings) already favors small, revealing experiments. The opportunity is to choose the order of work so that a useful answer can make whole branches of investigation unnecessary. This report proposes how. Its examples are illustrative and the savings remain unmeasured.

## Working rubric

Execution efficiency describes the cost of getting a trustworthy review of the requested change, from invocation through delivery. These are proposed dimensions for this investigation, separate from the [approved rubric](intent.md#quality-rubric).

| Dimension | What it values |
|---|---|
| **Turnaround** | How readily the developer can get the completed review while the change is still fresh in mind. |
| **Resource economy** | How little computation, context and tool use the review consumes for the understanding it produces. |
| **Proportionality** | How well effort follows the difficulty, uncertainty and consequences of the behaviors under review, including small changes with far-reaching effects. |
| **Follow-up economy** | How affordable it remains to review successive edits, including the cost of recovering, checking and maintaining prior knowledge. |
| **Developer effort** | How little preparation, supervision and evidence gathering the developer must supply to obtain the review. |

Parallel investigations can shorten the wait while duplicating expensive work. A detailed handoff can make the next review quick at considerable cost to every first review. Asking the developer to explain each edit can make the agent look economical by moving work onto the person it serves. Reading the resulting findings belongs to consumption efficiency.

Compare costs for reviews that meet the same obligations. Missing a regression, skipping the challenge to a finding or quietly reviewing the wrong snapshot invalidates the comparison. A clean review can be worth every bit of its cost.

## What seems worth borrowing

**Cover the change before concentrating effort.** Establish the requested comparison and identify the distinct behavioral effects across it. If there is nothing in scope, finish. Otherwise use this first look to notice interactions and decide where to go deeper. A large mechanical edit may share one guarantee across many sites. A one-line change to when an operation completes may affect every caller. Check for exceptions before treating sites as equivalent.

**Order dependent work by what it can eliminate.** Ask which accessible observation could distinguish the live explanations. Prefer a check that settles several concerns at once, or one that could make an expensive next step unnecessary. A cheap check that yields the same answer under every explanation buys little. When a direct experiment would settle a question that source reading leaves obscure, it can be the economical first choice.

**Overlap work that will be needed either way.** Once the snapshot is known, the changed producer and its consumer may both need inspection regardless of what either reveals. Retrieve them together when practical. Defer a costly reproduction that only one answer would justify. Include setup, output volume and the work of reconciling answers when deciding whether parallelism helps.

**Recover prior reasoning only while it pays.** The [convergence report](convergence.md) explains when a conclusion still holds. Efficiency adds a separate question. Is it easier to establish that the old reasoning applies than to answer the question directly today?

| Available context | Economical choice |
|---|---|
| A prior explanation identifies a costly investigation, its version and the few assumptions that mattered. | Check the intervening changes against those assumptions. Reuse the conclusion where they still hold. |
| A previous report says only that the review was clean. The relevant decision is visible in a short function and its caller. | Read them. Searching a long conversation for a possible earlier explanation may cost more than deriving it again. |
| The old finding is clear but the previous snapshot is unavailable. | Use the failure sequence as a lead during a normal review of the requested change. Avoid claims about which revision introduced or fixed it. |
| A shared contract changed while several unrelated behaviors stayed stable. | Reconsider the conclusions that relied on that contract together. Preserve independent conclusions where their basis is still verifiable. |

Keep a concise reason in available context when it will help. A permanent review log, additional developer paperwork or a reconstruction of every previous round would charge every review for a future benefit that may never arrive.

## Worked example — what would another check buy?

In the [recall example](recall.md#worked-example--a-successful-save-loses-work), revision A finishes saving after the user has edited it into B. The callback clears the unsaved flag. Closing before the next save can discard B. Suppose the developer asks for review of a staged change to that callback.

First inspect the staged change and establish the expected protection for unsaved edits. Locate the actual completion paths and the close decision in that snapshot. Those observations serve both discovery and validation. Here are alternative outcomes.

| What the reviewer learns | Where to spend effort next | Work that can be avoided |
|---|---|---|
| Close independently compares B with durable A and warns. | Retire the silent-close theory. Check whether another affected consumer, such as the next-save scheduler, relies on the cleared flag. | Reproducing the flag change to prove silent loss on close. |
| Close trusts the flag. Editing remains possible during a write, success clears the flag unconditionally, and no other protection intervenes. | Trace A, B, completion and close against the actual code. Challenge the sequence by checking for ordering guarantees and recovery before reporting loss. | A full application run if the source already establishes the sequence and consequence. |
| A dispatcher might serialize edits with completion. Its contract is unclear. | Inspect the dispatch boundary. If still ambiguous, use an available isolated trace of the requested snapshot that can distinguish the event orders. | Repeating ordinary saves that never edit during a write. A failed attempt to reproduce proves little. |
| The working tree contains a guard absent from the index. Only the working tree can run. | Reason from staged source. Disclose a material gap if the ordering question remains unresolved. | Running the working copy to establish staged behavior or asking the developer to rearrange their work. |

On follow-up, suppose the fix adds a revision check. If ordinary completion and retry both enter the same guarded update, establish that fact once and check whether both supply the right revision. If retry substitutes the current revision for the saved one, the shared helper proves very little. **The saving comes from sharing the proof of what the helper does while preserving the separate question of what each caller passes.**

## What each field contributed

### Query planning — count the cost of getting started

[PostgreSQL's EXPLAIN guide](https://www.postgresql.org/docs/current/using-explain.html) distinguishes startup cost from the cost of running a plan to completion. A parent operation can stop reading before a child finishes, which changes the appeal of plans with expensive setup.

A full environment build might support many experiments. If inspecting the close decision could eliminate the only reason to build, inspect it first. Conversely, several independent questions that genuinely need the environment can justify paying setup once. The analogy applies to an individual question. Finding one bug leaves the rest of the change in scope.

### Build systems — charge for reuse

[Bazel's remote caching guide](https://bazel.build/remote/caching) describes checking existing outputs, downloading cached results and executing missing actions. It identifies network speed as a factor in choosing a cache.

A reviewer also pays to locate, read and validate a previous result. Recover an expensive ordering analysis when its assumptions are easy to check. Recompute a local comparison when that is simpler. Human explanations lack a build system's declared inputs, so an unchanged filename cannot certify reuse.

### Manufacturing — reduce time spent waiting

The [Lean Enterprise Institute's account of die changes](https://www.lean.org/lexicon-terms/single-minute-exchange-of-die/) distinguishes setup that requires a stopped machine from preparation that can occur while it runs.

If a necessary isolated check is running, use that interval to examine an independent caller. If the caller could have ruled out the need for the check, read it first. The useful distinction is between unavoidable waiting and avoidable work. There is no implied background activity between review requests.

### Survey design — let one answer retire a branch

[ODK's form logic](https://docs.getodk.org/form-logic/) uses expressions over earlier answers to determine whether whole groups of questions apply.

An established guarantee that editing is disabled for the entire write can retire several interleavings. Check whether it covers every supported edit path, including undo or programmatic changes where relevant. In review, an unknown answer must remain distinguishable from a negative one. A missing UI control alone cannot settle reachability.

### Field archaeology — vary the density of investigation

An [archaeological survey reported by the National Park Service](https://irma.nps.gov/DataStore/FileSource/Get/2192476?filename=Ahlman2005_ArchaeologicalOverview.pdf#page=42) used closer spacing between shovel tests after finding cultural material.

Start with a view of the whole change. When one callback confuses a saved revision with the current revision, inspect other paths that carry the same identity, including retries. In software the connection can cross directories. A credible high-consequence dependency merits attention even before a first defect appears.

### Astronomy — adjust effort to the quality of observation

[DESI's account of its sky survey](https://www.desi.lbl.gov/2026/04/15/desi-reaches-mapping-milestone-surpassing-expectations/) describes varying exposure time with atmospheric conditions and sky brightness to obtain consistent data.

A clear ordering contract can settle a question quickly. Opaque scheduling may justify a trace for the same question. Unlike a telescope, a reviewer can spend longer observing the wrong thing without gaining information. Change the observation when repeated runs cannot distinguish the explanations.

## What to carry into the skill

The strongest ideas fit in one instruction alongside the existing scope, validation and editorial guidance.

> Identify the affected behaviors across the requested change. For each material uncertainty, prefer the least costly evidence that could settle it. Share work across paths where the same reasoning applies, check the assumptions that differ, and pursue consequential effects until the evidence supports a judgment or a material limitation is clear.

Keep the six analogies out of the routine procedure. Fixed time limits, mandatory parallel reviews and a required history search could all make frequent use more expensive or less reliable. Preserve the dedicated editorial pass. Having the developer untangle a rushed finding defeats the purpose of saving execution time.

## What remains unproven

A useful comparison would review the same snapshots with the initial proposal and with the added guidance. Include a genuinely clean edit, a small change with a distant regression, a retry that passes the wrong revision and a follow-up with poor history. Compare the supported findings, missed consequences, diagnosis and disclosed limitations before interpreting elapsed time, model usage, tool work and developer intervention. Include the cost of the first review when judging savings on the second.

The critical failure to look for is premature dismissal. Can the reviewer abandon the disproved close theory and still discover that the same flag suppresses the next save? That case separates eliminating a wasted investigation from losing a real defect. Whether the resulting wait and expense make developers willing to run the skill routinely remains a question for actual use.
