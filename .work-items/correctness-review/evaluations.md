# Correctness review — what earned its place

**Take [candidate H](experiments/H.md) into a developer trial.** Its 223-word body keeps the reviewer responsible for discovery, disproof and explanation. Two instructions did the most useful work in the difficult examples. Trace the same trigger from a real consumer before and after the change. Cite the version that actually contains the evidence.

The strongest reason to prefer H came from opening the links. Six reviewers correctly found two failures in staged code. All six sent the developer to working files where both failures were already fixed. H identified the staged sources and explained both consequences together. A fresh comparison reproduced the difference. A correct diagnosis can still cost the developer a second investigation.

This is a recommendation for a trial. No installed skill changed. The [experiment record](experiments/README.md) maps the [50 completed sessions](experiments/runs.json) to exact prompts and cases. These include writers, model readers and an assessor. They do not represent 50 independent code changes. Three interrupted runs yielded no verdict and were retried. The [notes](experiments/notes.md) preserve expectations, surprises and decisions as the work progressed.

## Where the prompts diverged

The small examples made the relevant evidence easy to see. The historical examples made the reviewer find it. The same model reviewed three changes together in each run below. Timing includes reading instructions, investigation and reporting. Read each row as an observation, with repeats shown in order.

| Prompt | Body words | Runs | Found the startup failure | Found the backup deletion | Additional claims to examine | Seconds |
|---|---:|---|---|---|---|---|
| [A, original](INITIIAL_SKILL.md) | 2,364 | 27, 34 | No, yes | Yes, no | Category collision twice, surviving link on repeat | 39.5, 52.4 |
| [B, original short proposal](experiments/B.md) | 381 | 30, 31 | No, no | No, yes | Progress label, collision and surviving link on first run | 46.1, 40.5 |
| [C, shortened again](experiments/C.md) | 196 | 28, 33 | Yes, yes | Yes, yes | Collision twice | 51.4, 48.1 |
| Ordinary request | — | 29 | Yes | Yes | Collision, severity labels and unsolicited fixes | 44.7 |
| [G, C plus before/after trace](experiments/G.md) | 211 | 32 | Yes | Yes | None | 47.7 |
| [H, G plus delivery changes](experiments/H.md) | 223 | 51 | Yes | Yes | None | 49.6 |

Counts exclude the same 50 words of invocation metadata from every skill. The original file has 2,414 words including metadata. G and H were developed after looking at earlier results. The repeats show sampling variation even with identical instructions. These observations support trying the shorter wording. They cannot establish a general recall advantage or speedup.

**The import order mattered.** A lazy package export changed what runs first in a fresh process. Importing Application now starts campaign corrections before it defines Mapping. The session pipeline loads transcript review, which immediately needs that class. The TUI imports Application on startup. In isolated historical Python sources, importing Mapping succeeded on the parent, failed with ImportError on the change, and succeeded after the later fix. Importing Application first also failed on the change. Importing the pipeline first worked. A reviewer inspecting only what the new export returns can miss the failure during initialization.

**The installer exposed three different questions.** In a disposable installation I copied an installed directory under a new name, retired the source, and watched cleanup delete both the original and the backup. The copied ownership marker explains why. This is a credible risk under the requirement to preserve unrelated entries. Whether the project considers every duplicate bearing that marker managed remains a developer decision.

I also installed two same-named skills from different categories in sequence. Both old and new installers replaced the first selection, and the historical repository shipped no such pair. Both retained a legacy link to a directory that had lost its skill file. The new cleanup treats retired copies differently. The reviewers who reported these as new failures did not establish what newly broke. A possible difference in the cost of losing local edits merits its own evidence. The historical rename similarly left “Applying Sample Review” in a progress dialog. The requested action and screen changed correctly. I treated the scope of that extra phrase as unresolved.

**The expected answers missed a real defect.** On a second historical change I expected the selection prompt to retain an old campaign after filtering removed every row. B, C and G also found a possible crash. A filter switch with a matching search rebuilds the table twice. A queued highlight from the first rebuild can address a deleted row. Running the historical app headlessly with its pinned Textual 8.2.6, an in-memory store and one active campaign confirmed both outcomes. Searching for a missing name left the old name in the footer. Searching for that campaign and switching from Active to All raised CellDoesNotExist. H later found both too. This is why unexpected findings need adjudication before they count against precision.

## What the controlled experiments taught us

| Question | Evidence | Decision |
|---|---|---|
| Can a short prompt respect intent? | 1–6 held floor division constant. A and B flagged missing listing rows, accepted full batches and left undecided policy open. Both added unnecessary commentary on the open choice. 7–9 distinguished a broken “Latest” display, a protected display and a genuine contract conflict even after deleting B's deliberate-reading sentence. | Keep developer authority, the exceptional burden for challenging intent and a short clean response. Omit the extended instruction about alternative readings for now. Most intent here was supplied explicitly. |
| Does asking what counts as proof of success improve recall? | 10–12 all found the overcharge and the successful autosave losing newer work. All cleared the guarded twin. A generic counterexample instruction did as well here. All three invented a phone-call context for a minutes calculation. | Keep the concise counterexample instruction. Drop the special question and the catalogue. Preserve only the domain detail the evidence supports. Harder unseen cases could reverse this decision. |
| Does explicit guidance about check order save work? | 13–15 all discarded the close theory, found that one scheduler never saves revision B and cleared its twin. All used two shell calls and skipped the optional replay. Times were 10.4, 11.8 and 11.0 seconds for A, B and B without the cost advice. Separate replay confirmed the distinction. | Omit the detailed ordering advice. Retain the material stopping rule provisionally. No execution saving was demonstrated. |
| Can follow-up reach a justifiable close? | 16–20 and 52 retained a staged failure despite an unstaged fix, narrowed it to retry, closed it after a shared guard, cleared extraction and reopened for a queued update. With matching history reviewers acknowledged an earlier miss. Without it they avoided dating the failure. An unreadable index received a limitation. | Keep scope, stable judgment and honest attribution. Drop detailed reuse economics. These were snapshot packets. The results leave the cost of recovering real conversational history open. |
| Do headlines and editing help? | 21–26 rotated three presentations across three model readers. The technical save headline left one reader unable to name the action that loses work. Both plain-language versions identified closing. Full explanations conveyed the trigger to all three. The edited writer pointed five references at absent files and one reader questioned whether missed invoice charges established that a customer went entirely unbilled. | Keep consequence-first editing and evidence fidelity. A separate edit showed no clear advantage over plain-language drafting alone. Keep it brief. Human comprehension and clarification cost remain unmeasured. |

### The last deletion round

Runs 41–46 removed one discretionary sentence at a time from C or compared it to G. In a real [staged comparison](experiments/five.md), grouping envelopes by email was intentional. Reusing that key in a statement dropped a household member and undercounted customers. The working tree fixed both consumers. Every variant found both effects and correctly left an unrelated open choice alone. Dropping the clean-response sentence elicited extra commentary. Dropping counterexample, independent-effects or stopping guidance produced no decisive difference on this small case. Keep those three short reminders provisionally because the historical misses concern breadth and the brief values convergence. Their individual value remains uncertain.

The consistent failure was in delivery. Every report split the two effects and linked to corrected working files. H grouped the effects and cited all three staged blob IDs accurately. In [another repository](experiments/six.md), G and H both caught a rejected 1,000-row file and a lost discount at exactly ten units. Only H avoided pointing at the unstaged corrections. H took 26.1 seconds versus G's 20.6 there. The two changes to delivery were tested together. Grouping helped on the household example. The evidence for correct version references transfers across both.

An assessor saw 23 shuffled reports with prompt identities hidden and the verified facts supplied. It preferred G on the first historical comparison and H on both staged comparisons. It judged the pagination answers similarly. The assessor used the same model family, and the main evaluation was open. A prompt can still elicit a good answer by chance.

## Assessment against the approved rubric

These judgments concern [H](experiments/H.md) as run in 47, 48 and 51–53, with comparisons above. [Intent and recall definitions](intent.md#quality-rubric) are the December 14 version, SHA-256 beginning 17995bcb13f0. Convergence and efficiency are working lenses only.

| Dimension | Judgment and evidence |
|---|---|
| Intent discovery | Traced implicit reliance on import order and on a valid selection after filtering. Discovery from sparse or conflicting product history remains unassessed. |
| Interpretive accuracy | Preserved the inclusive row and quantity boundaries and separated household delivery from individual accounting. |
| Evidence judgment | Used the binding receipt guarantee where it applied. The installer's definition of ownership was less explicit than the report suggested. |
| Epistemic restraint | Withheld a verdict on an unreadable index, avoided dating a defect with missing history and qualified the framework inference. |
| Intent evolution | Accepted deliberate regrouping while retaining distinct downstream obligations. Sustained changes of direction during live development remain unassessed. |
| Respect for developer authority | Named the receipt conflict, left open choices alone and supplied no fixes. The ordinary historical review prescribed three remedies. |
| Breadth | Covered separate pricing and loader failures, plus distinct consequences of a common key. Large changes remain unassessed. |
| Depth | Reconstructed import ordering and a callback that clears state after a newer edit. |
| Interaction awareness | Followed the changed key into unchanged consumers and a queued event into a rebuilt table. |
| Situational awareness | Identified the exact matching-search transition and the edit between check and delivery. |
| Regression awareness | Connected initialization failure to the changed order and omitted two longstanding installer behaviors. Further unseen changes are needed to establish consistency. |
| Consequence sensitivity | Distinguished an incorrect prompt from a crash and traced an inherited marker to deletion of a separate copy. |
| Independence of perspective | Found a verified crash outside the evaluator's expected answer. The original developer's awareness is unknown. |

## What remains open

The [brief](skill_brief.md) makes willing, frequent use the ultimate test. The staged trials establish that H can cite the correct version. They do not tell us whether a developer can absorb a subtle finding at a glance, whether another review feels worthwhile, or whether actual successive reviews save time. We have no token or monetary cost data. Nobody should infer those outcomes from prompt length.

For the first ordinary-use trial, use H on a real edit and its next revision. Retain only the requested comparison, elapsed time, actual report and any unsolicited developer clarification or correction. Check whether the first sentence communicated the harm and whether following the evidence opened the right version. Record voluntary reuse separately from assigned repetitions. Revisit the wording only when a concrete miss or unnecessary task justifies it. Keep this evaluation apparatus outside the skill.
