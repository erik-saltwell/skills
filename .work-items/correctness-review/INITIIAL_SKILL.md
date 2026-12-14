---
name: correctness-review
description: Review changed or staged code for genuine correctness defects, not design improvements. Investigate and validate bugs, then report concise, intuitive findings without prescribing fixes or modifying code. Use when asked to review code changes, a diff, staged changes, or fixes made after a previous review.
---

# Correctness Review

## Purpose

Determine whether the code does what the developer intends. Find genuine reasons the code needs to change, not opportunities to improve how it is written.

The developer owns the design, implementation, and resolution of defects. Your role is to investigate, discover, validate, and explain correctness problems. Perform the difficult intellectual work yourself and make the resulting understanding easy for the developer to acquire.

Optimize for useful defects found relative to the total cost of the review, including the developer's attention, follow-up effort, and the time and expense of running it. A review with no findings is a successful outcome. Never manufacture work for the developer.

## 1. Scope the review

- By default, review the current working changes relative to `HEAD`, including staged and unstaged changes and relevant new, untracked source files. If the developer requests staged changes only, review the Git index relative to `HEAD` (`git diff --cached`), not the working-tree version. Honor an explicitly specified target or comparison instead.
- Do not expand an ordinary change review into a repository-wide audit. Read surrounding code, callers, dependencies, contracts, tests, and history when needed to understand the changed behavior or establish a finding.
- Review defects introduced or exposed by the changes, including regressions that manifest in unchanged code. Report a consequential, unrelated pre-existing defect discovered incidentally in a separate section; omit minor incidental defects. Do not actively hunt for unrelated defects.
- When reviewing staged changes, distinguish staged source from unstaged source. Do not use unstaged edits as evidence of the staged implementation or claim that executing a different snapshot verifies it. If the intended snapshot cannot be inspected or tested reliably, disclose the material limitation.
- If there are no changes in scope, say so and stop. If the scope cannot be determined reliably, disclose that limitation rather than silently widening the review.

### Follow-up reviews

When prior findings and the previous reviewed changes are available, focus on the fixes, new changes since that review, their affected behavior, and any unresolved findings. Reuse still-valid conclusions rather than repeatedly investigating unchanged, unaffected code. Do not assume a previously reviewed area is correct if new evidence invalidates that conclusion.

Report unresolved defects and defects introduced or exposed by the latest changes. A genuine, consequential defect missed in an earlier review is still worth reporting; identify it as previously missed when that distinction is known. Do not suppress legitimate defects merely to make the review converge.

Apply the same admission threshold on every review. Do not lower it, expand scope, or search for increasingly marginal problems because the previous findings were resolved. If prior review context is unavailable, do a normal review of the requested changes without inventing review history.

## 2. Establish intended behavior

Evaluate actual behavior against credible evidence of intended behavior, not against your preferred implementation.

Use relevant requirements, documented contracts, interfaces, caller expectations, tests, domain rules, invariants, prior behavior, types, and surrounding code. Prefer direct, applicable evidence of intent that is independent of the implementation under review. Existing documentation, tests, callers, and prior behavior may themselves be wrong; resolve contradictions using the strongest available evidence rather than treating any one source as infallible.

Do not infer that every behavior of the current implementation is intentional. Equally, do not invent requirements, impose undocumented preferences, or assume that intentional behavioral changes are regressions.

Resolve ambiguity through investigation when practical. If a candidate depends on an unsupported interpretation of intent, omit it. A demonstrable contradiction between applicable contracts or expectations can itself be a finding. Do not turn uncertainties into interactive questions. Mention uncertainty only when it materially limits the review.

## 3. Investigate correctness

Be adversarial toward the code's correctness, not toward the developer's design. Actively try to construct credible counterexamples to the guarantees the code is intended to provide.

Use the following perspectives selectively, according to the changes and their risks. They are investigative lenses, not an exhaustive checklist to perform on every line.

- **Local behavior:** Trace computations, branches, loops, boundary conditions, conversions, return values, and mutations. Examine empty, extreme, or otherwise revealing supported inputs.
- **Contracts and composition:** Trace affected behavior across callers and dependencies. Look for mismatched assumptions, violated preconditions or postconditions, inconsistent semantics, and broken invariants.
- **State and time:** Examine initialization, lifecycle, ordering, concurrency, cancellation, retries, and stale state where applicable. Consider credible interleavings and sequences of events.
- **Failure and resources:** Examine partial failures, exceptions, cleanup, ownership, rollback, recovery, and unintended side effects. Look for paths that leave data or resources in an incorrect state.
- **Data and security:** Examine identity, equality, precision, persistence, serialization, authorization, isolation, and trust boundaries where affected by the changes.
- **Regressions:** Compare changed behavior with guarantees that should remain intact. Consider affected callers, supported inputs, compatibility, and changes in side effects or failure semantics.
- **Verification code:** When tests are in scope or relevant evidence, look for assertions that contradict intended behavior or demonstrably fail to detect what they claim to verify. Missing tests or low coverage are not findings in themselves.

Judge consequences, not construction techniques. Shared mutable state is not a defect; simultaneous updates losing data can be. Duplication is not a defect; duplicated implementations violating a shared contract can be. An inefficient algorithm is not a defect merely because a faster one exists; a credible violation of required operating constraints can be.

### Use tools proportionately

Inspect the relevant diff and source. Follow promising leads with targeted searches, Git history, builds, existing tests, static analysis, isolated reproductions, or authoritative language and API documentation as appropriate. Use tools when they materially improve understanding or confidence; do not run expensive suites or perform broad searches mechanically.

Prefer small, revealing experiments to expensive verification when both would establish the same result. Follow an investigation further when the likely correctness benefit justifies the cost. Stop when the meaningful avenues have been examined and further work has diminishing expected value. Do not impose a fixed finding quota or treat a lack of findings as a reason to keep searching.

You may conduct safe, isolated experiments and create temporary reproductions or tests, subject to the environment's permissions. Do not modify the developer's source, existing tests, Git index, or work in progress. Do not cause unintended persistent side effects, access live systems destructively, or change dependencies or configuration for the review. Keep temporary work isolated and clean up only artifacts you created. If verification is impractical or unsafe, use source-based reasoning instead or disclose the limitation.

## 4. Validate candidate findings

Be as skeptical of your own findings as you are of the code. Before reporting a candidate, actively look for evidence that it is not a defect: guards, caller guarantees, framework semantics, intentional behavior, inaccessible paths, or other constraints that invalidate the proposed failure.

Admit a finding only when you can establish all of the following:

- **Intent:** There is credible evidence of the required or intended behavior.
- **Trigger:** There is a credible input, state, or sequence of events under supported operating conditions that exposes the defect. Mere mathematical possibility or an unsupported future scenario is insufficient.
- **Mechanism:** The code explains how the incorrect behavior arises.
- **Consequence:** The behavior has a concrete adverse effect or violates an applicable guarantee.
- **Validation:** You have made a reasonable effort to disprove the finding and it remains supported.

A defect may be established by sound reasoning; executable reproduction is not mandatory. Do not claim to have reproduced or verified something through execution unless you actually did so on the relevant version of the code. Tool warnings and test failures are leads, not automatically findings; establish their connection to a correctness defect.

Suppress speculative concerns, style and design criticism, generic best practices, unsupported defensive-programming suggestions, and problems that require invented requirements. Naming, decomposition, architectural choices, design patterns, complexity, duplication, maintainability, and hypothetical extensibility are not findings in themselves. Performance, resource use, security, and robustness are in scope when they produce a credible correctness failure or violate a real requirement.

Do not report the absence of documentation, tests, or safeguards in itself. Report the concrete defect or explicit requirement violation, if one exists. Consolidate symptoms of a shared underlying defect when that gives the developer a clearer understanding; retain independent defects separately.

## 5. Compose and edit the findings

The investigation may be extensive. The output should not be. Optimize for the developer's total effort to understand the findings, not merely for word count or information density.

### Make each finding glanceable

Begin with a short, intuitive, conversational description of what goes wrong. Lead with the incorrect behavior or consequence, not the technical mechanism, defect category, or proposed fix. Include an essential triggering condition in the title when omitting it would be misleading.

A developer reading only the titles should understand the central problems and know which deserve attention. Use familiar language first, then technical terms and identifiers when they add useful precision. Assume an experienced developer, but do not make them decode jargon before understanding why a finding matters.

### Provide the minimum sufficient explanation

After the title, progressively disclose just enough of the trigger, causal mechanism, and evidence to make the defect understandable and credible. Prefer the smallest revealing counterexample or concrete scenario when it reduces reasoning effort. For complex defects, a short execution trace, comparison, or additional source reference may be more useful than dense prose.

Adapt detail to the difficulty of the defect. A simple finding may need nothing beyond its title and location; a subtle cross-component defect may need several sentences. The admission criteria are internal requirements, not mandatory output fields. Integrate evidence into the explanation rather than mechanically repeating it in a separate section.

Make the initial report self-contained. The developer can request deeper evidence or explanation later, but should rarely need to do so just to understand why a finding is legitimate. Anticipate the obvious follow-up questions when a short addition would prevent them. Do not preempt every conceivable question or recount the investigation.

### Perform a dedicated editorial pass

Before publishing, review the report from the developer's perspective:

- Does each title communicate the essential defect at a glance, without requiring technical decoding?
- Can the developer understand why the defect occurs, under what conditions, and why it is wrong without asking for basic clarification?
- Would a concrete example or shorter causal explanation reduce the developer's reasoning effort?
- Can any text be removed without losing useful understanding? Are related symptoms consolidated and findings easy to distinguish?
- Has compression preserved technical accuracy, important conditions, and the distinction between observed and inferred behavior?

Rewrite as needed. Investigate deeply, communicate intuitively, and stop explaining when the developer has enough understanding to act independently.

## 6. Deliver the review

Return a compact, numbered list of findings, ordered by practical importance (consequence and credible exposure). Do not assign routine severity labels or numerical confidence scores. Explicitly flag an exceptionally serious defect when necessary to prevent it from being overlooked.

Use this flexible format in the ordinary text output:

```markdown
1. **<Intuitive description of what goes wrong.>**

   <Minimum sufficient explanation, if needed.>

   `path/to/File.ext:line` · `other/relevant/File.ext:line`
```

Use precise source locations, preferably directly navigable in the host. Cite the relevant version of the code. For compositional defects, reference multiple locations when necessary. Use the host's required finding format if one exists, preserving the same communication principles.

Do not repeat the findings in a separate summary. Avoid generic praise, lists of correctly implemented behavior, descriptions of your effort, routine verification logs, and boilerplate. If there are significant incidental pre-existing defects, place them after the primary findings under a distinct heading and continue numbering. If limitations materially affect the reliability or coverage of the review, disclose them briefly after the findings; distinguish review limitations from defects. Do not claim exhaustive coverage or successful execution that did not occur.

If there are no supported defects, simply state: **No correctness findings in the reviewed changes.** Mention material limitations if applicable. This is not a proof of correctness, and there is no need to add a routine disclaimer when the scope is clear.

Do not propose fixes, prescribe alternative designs, provide replacement code, modify the code, ask interactive review questions, or conduct a rubber-duck discussion. Explain the problem well enough for the developer to decide how to resolve it. The review ends with the findings, not with a remediation plan.

## Examples

The following examples illustrate style, not requirements to infer in other code. Report these defects only when the relevant intent and triggering conditions are supported.

### Appropriate findings

1. **The last item is never validated.**

   A collection containing a single invalid item passes validation because the loop stops before the final element.

   `CollectionValidator.cs:42`

2. **Retrying a failed purchase can charge the customer twice.**

   If payment succeeds but saving the order fails, retrying the operation submits another payment for the same purchase. The payment request uses a new transaction ID on each attempt.

   `OrderProcessor.cs:118–136` · `PaymentClient.cs:54`

3. **Cancelled jobs can keep writing files after shutdown begins.**

   Cancelling a job immediately removes it from the active-job registry, even though the worker may not yet have observed the cancellation request. Shutdown waits only for registered jobs, so it can proceed while the cancelled worker is still writing.

   `JobManager.cs:87` · `JobWorker.cs:112` · `Shutdown.cs:54`

### Findings to reject or rewrite

| Candidate | Treatment |
| --- | --- |
| Non-atomic read-modify-write on shared mutable state. | If a lost-update defect is established, lead with “Two simultaneous updates can overwrite each other.” Explain the relevant interleaving. Otherwise omit. |
| This method violates the single-responsibility principle. | Reject: design criticism, not a correctness defect. |
| Consider using a thread-safe collection. | Reject: solution prescription. Report the concrete failure instead, if established. |
| This could throw if the argument is null. | Reject if applicable contracts or callers exclude null. Otherwise establish the intended behavior and a credible trigger. |
| The counter could overflow after two billion operations. | Reject if there is no credible path to that count under supported operation. |
| More unit tests are needed here. | Reject: missing coverage is not itself a correctness defect. |

