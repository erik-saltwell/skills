# Borrowing Brilliance: Designing High-Leverage Code Review Findings

**Project:** Inside-Out AI-Assisted Development — Correctness Review  
**Date:** December 14, 2026  
**Status:** Design research and rationale; companion to `SKILL.md`

## Executive summary

The Correctness Review skill delegates defect discovery and diagnosis to AI while leaving software design and remediation with the developer. Its effectiveness depends not only on finding real bugs, but also on how efficiently the developer can acquire the resulting understanding.

Our Borrowing Brilliance exercise examined six fields that face related communication problems: aviation, radiology, journalism, intelligence analysis, user experience design, and education. The strongest transferable mechanisms were consequence-first headlines, minimum sufficient causal explanations, attention-aware reporting, concrete counterexamples, integrated evidence, and a dedicated editorial pass.

The central conclusion is that **communicating a finding is a substantive intellectual task, distinct from discovering and validating it.** The AI should do all three well. Optimize the developer's total consumption cost, not the number of words in the report.

## 1. Problem framing and method

The problem, abstracted from software engineering, is: How can a specialist communicate independently discovered problems to a busy expert who retains responsibility for understanding and resolving them?

The recipient needs to quickly grasp what is wrong, judge its significance, understand the cause, and trust the conclusion without reconstructing the entire investigation. More detail should remain available, but should rarely be needed to understand a finding initially.

We used the Borrowing Brilliance approach: frame the problem, abstract it, select analogous domains, extract transferable mechanisms, combine those mechanisms, and synthesize design proposals. The analogies are sources of design hypotheses, not proof that a practice will work equally well in code review.

The optimization target is the combined cost of scanning, reading, reasoning, and follow-up. False positives impose additional costs by forcing developers to investigate and reject claims that should never have been reported. Knowledge leverage increases when useful understanding increases without a corresponding increase in human effort.

## 2. Cross-industry findings

### 2.1 Aviation: attention management and alarm prioritization

**Source mechanism.** Flightcrew alerting requirements prioritize alerts by urgency and seek to minimize false and nuisance alerts. [1]

**Transfer.** Treat developer attention as a scarce resource. Consolidate related symptoms into a single finding when they share an underlying defect. Order independent findings by practical importance, rather than discovery order. Do not generate additional alerts just to demonstrate effort.

**Example.** Instead of three findings about stale billing reports, dashboards, and customer totals, report: **Editing an invoice can leave customer balances outdated.** Explain that the update leaves a shared cached balance unchanged and identify the affected consumers.

**Boundary.** Unlike a cockpit, a code review is not usually an emergency. Do not suppress independent, credible defects merely because other findings are more important. Routine severity badges are unnecessary; exceptional hazards can still be flagged explicitly.

### 2.2 Radiology: diagnostic impressions rather than raw observations

**Source mechanism.** Radiologists synthesize technical observations into conclusions for referring clinicians. A survey of 477 clinicians published online in 2024 found that 62.5% preferred a blended reporting format over purely narrative or highly templated reports. [2]

**Transfer.** Report the synthesized defect rather than the collection of observations that led to it. Use a consistent outer format, but permit the explanation to vary according to the complexity of the issue.

**Example.** **A cancelled download can still overwrite an existing file.** Removing the download from the active-job registry does not stop the worker immediately; it can still write the destination before observing cancellation.

**Boundary.** Borrow diagnostic synthesis, not recommendations for treatment. The developer decides how to fix the defect. Do not force every finding into an elaborate multi-field template.

### 2.3 Journalism: the inverted pyramid

**Source mechanism.** Inverted-pyramid news writing presents the most important information first and arranges supporting details in descending order of importance. [3]

**Transfer.** Make each stopping point useful. The headline should communicate the actual defect, not merely its technical category. Subsequent text adds the trigger, causal mechanism, and evidence as needed. We call this property *prefix completeness*.

**Example.**

- Headline: **Two customers can reserve the same seat.**
- Trigger: Both customers attempt to reserve an available seat simultaneously.
- Mechanism: The availability check and reservation write are separate operations, so both requests can pass the check before either writes.
- Evidence: Relevant source locations, with reproduction details only if useful.

**Boundary.** Preserve essential qualifications in the headline. A dramatic but misleading headline is worse than a slightly longer, accurate one. Do not omit evidence necessary for first-read comprehension.

### 2.4 Intelligence analysis: evidence and inference

**Source mechanism.** US intelligence analytic standards distinguish source information from assumptions and judgments, and communicate relevant uncertainty. [4]

**Transfer.** Make the basis for a finding apparent without requiring the developer to reconstruct the analysis. Differentiate a reproduced failure, a defect established by source reasoning, and a contradiction with a documented contract. Integrate that distinction into natural prose when possible.

**Example.** “The documented contract promises sorted results, but the early-return branch skips sorting.” This gives the developer both the reason the behavior is incorrect and the mechanism responsible for it.

**Boundary.** Do not import routine speculative assessments or numerical confidence scores. The review skill should admit only sufficiently supported correctness findings. Never claim an executed reproduction when the defect was inferred from source.

### 2.5 UX design: information scent and scanning

**Source mechanism.** Nielsen Norman Group's eye-tracking research describes a layer-cake scanning pattern in which readers primarily inspect headings and selectively read associated text. Descriptive headings help readers locate relevant information efficiently. [5]

**Transfer.** Treat a code review report as an interface for attention and navigation. Use visually distinguishable, informative headlines; stable numbering within the report; predictable formatting; and precise, preferably navigable, source references. Avoid duplicative executive summaries when a list of good headlines already serves that purpose.

**Example.** Compare “Concurrency issue,” “Validation issue,” and “Error handling” with “Simultaneous edits can lose data,” “The last item is never validated,” and “Failed saves report success.” The second set transfers useful understanding even when the developer reads nothing else.

**Boundary.** Consistency should aid navigation, not create boilerplate. Do not impose fixed-length explanations or ornamental formatting.

### 2.6 Education: worked examples and cognitive load

**Source mechanism.** Worked-example research studies how concrete demonstrations can reduce the cognitive load of learning, particularly for novices. The benefits depend on the audience, material, and presentation. [6]

**Transfer.** Instead of requiring developers to mentally simulate a general technical description, present the smallest concrete counterexample that makes the failure clear. For complex temporal defects, a brief execution trace may be more efficient than dense prose.

**Example.** **A collection containing one invalid item passes validation.** The loop stops at `Count - 1`, so a single-element collection is never examined.

For a concurrency defect, two requests reading a $100 balance and each approving an $80 withdrawal can illustrate the failure more directly than an abstract explanation of atomicity.

**Boundary.** Give a worked example of the failure, not a worked solution. The educational evidence does not directly establish benefits for experienced software developers; test this transfer empirically.

## 3. Combined design proposals

| Proposal | Borrowed mechanisms | Intended benefit |
|---|---|---|
| Self-contained headline | Journalism + UX | Understand the essential defect at a glance. |
| Minimum sufficient causal story | Radiology + education + journalism | Understand why the defect occurs without unnecessary reading. |
| Follow-up friction test | UX + radiology | Anticipate obvious questions without preempting every possible question. |
| Attention-aware reporting | Aviation + UX | Reduce noise, repetition, and navigation costs across the whole report. |
| Evidence-efficient explanation | Intelligence analysis + education | Transfer understanding and credibility in the same explanation. |
| Dedicated editorial pass | Combined synthesis | Deliberately optimize communication after validating findings. |

The resulting finding has a flexible structure: an intuitive consequence-first title, a causal explanation if needed, and precise source references. The explanation is as long as necessary and as short as useful. More complex findings may justify a small trace, comparison, or diagram.

A finding's internal admission requirements (intent, trigger, mechanism, consequence, and validation) are not mandatory output fields. The reviewer must establish all five, but need only communicate the information that materially helps the developer understand and verify the defect.

## 4. The editorial pass

The recommended workflow separates three intellectual tasks: challenge the correctness of the code, challenge the validity of the findings, and challenge the effectiveness of the communication. After the first two tasks, synthesize each defect and edit the report using the following tests.

| Test | Editorial question |
|---|---|
| Glance | Does the title alone communicate what goes wrong? |
| Plain language | Must the developer decode technical jargon before grasping the problem? |
| Sufficiency | Can the developer understand the defect without asking for basic clarification? |
| Counterexample | Would a concrete input or event sequence reduce reasoning effort? |
| Compression | Can anything be removed without losing useful understanding? |
| Fidelity | Has simplification distorted the defect, omitted a condition, or overstated the evidence? |
| Report-level attention | Are findings prioritized, consolidated where appropriate, and easy to reference? |

The editorial pass should be adaptive, not an expensive ritual. Simple findings need little editing; subtle findings merit more attention. An empty review needs no editorial elaboration.

## 5. Incorporation into V1 and future experiments

The December 14 V1 `SKILL.md` was checked against these proposals. It incorporates consequence-first headlines, minimum sufficient explanation, progressive disclosure, the editorial pass, concrete counterexamples, integrated evidence, consolidation, numbered findings, practical prioritization, and navigable source locations. It also explicitly discourages routine severity labels, confidence scores, repetitive summaries, and prescribed fixes.

Prefix completeness and the follow-up friction test are expressed through the instructions to progressively disclose detail and anticipate obvious questions, rather than as independent mandatory formats. Miniature traces and comparisons remain optional. More elaborate diagrams, interactive disclosure widgets, and evidence labels are not V1 requirements.

Later design decisions also constrain these ideas: review changed or staged code by default, keep execution economical enough for frequent use, maintain a stable finding threshold across repeated reviews, and do not pursue unrelated or marginal defects just to generate output.

### Evaluation hypotheses

| Measure | Proposed evaluation |
|---|---|
| Glance comprehension | Show developers only the headlines briefly; measure whether they can accurately describe each defect. |
| First-read comprehension | Show the full findings; assess whether developers can explain the trigger and cause without additional help. |
| Follow-up friction | Count clarification requests needed to understand a finding, excluding requests for fixes or optional deeper evidence. |
| Consumption efficiency | Measure time and effort to understand a review, controlling for defect count and complexity. |
| Precision and fidelity | Verify that edited findings preserve the actual defect, important qualifications, and evidence status. |
| Convergence and cost | Track repeated review cycles, marginal findings, and runtime/token costs on representative changes. |

A useful first experiment would hold the underlying validated defects constant and compare conventional technical-first reports, intuitive-first reports, and intuitive-first reports with an editorial pass. This isolates communication quality from defect discovery. Separately, assess the end-to-end skill on real and seeded defects, including clean changes and follow-up fixes. These are proposed experiments, not completed evaluations.

## 6. Guardrails for future iteration

Do not confuse brevity with cognitive efficiency, technical density with clarity, or progressive disclosure with withholding necessary explanation. Avoid changing the reviewer into a designer, an interactive rubber duck, or a source of speculative tasks. A review that has no credible findings is a successful review.

Preserve this report as rationale rather than copying it wholesale into the runtime skill. The agent needs concise operational instructions; maintainers need the deeper reasoning when considering revisions. Test new reporting mechanisms before increasing prompt complexity or execution cost.

## References and evidence limitations

1. US Code of Federal Regulations, [14 CFR § 25.1322 — Flightcrew alerting](https://www.law.cornell.edu/cfr/text/14/25.1322).
2. Kowalczyk et al., [Radiology Reporting Preferences: What Do Referring Clinicians Want?](https://pubmed.ncbi.nlm.nih.gov/39299861/), *Academic Radiology*, 32(1), 439–449. Online September 19, 2024; issue January 2025. DOI: 10.1016/j.acra.2024.09.006.
3. Purdue Online Writing Lab, [The Inverted Pyramid](https://owl.purdue.edu/owl/subject_specific_writing/journalism_and_journalistic_writing/the_inverted_pyramid.html).
4. Office of the Director of National Intelligence, [Objectivity and Intelligence Community analytic standards](https://archive.dni.gov/index.php/how-we-work/objectivity) (ICD 203).
5. Nielsen Norman Group, [Text Scanning Patterns: Eyetracking Evidence](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/).
6. Sweller and Ayres, [Worked Examples](https://doi.org/10.1093/oxfordhb/9780199841332.013.17), *The Oxford Handbook of Educational Psychology*, 2022.

The source-domain practices above were checked against these references. The specific transfers, synthetic examples, proposed rubric, and expected benefits are design hypotheses from our discussion. The Borrowing Brilliance exercise was a qualitative cross-domain exploration, not a systematic literature review or a controlled code-review study. No empirical performance claims are made for V1.
