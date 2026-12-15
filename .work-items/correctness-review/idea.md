# Intent fidelity in correctness review

**Reconstruct what the resulting software is expected to do.** A diff shows which lines changed. Tracing the old and new code can reveal which behaviors changed. Neither necessarily explains why the developer made the change. Reviewers can establish defects even when that motivation is unknown.

This synthesis applies the [approved intent fidelity rubric](intent.md#quality-rubric) to the [initial skill proposal](INITIIAL_SKILL.md). The principles below reflect the discussion. The review procedure is a proposal to try. Its effect on accuracy and review cost remains unmeasured.

## Agreed principles

- **The developer owns intent.** Coding is an act of discovery. An unanswered question may still be open, and a deliberate experiment may depart from an earlier design. Challenging an expressed intention requires clear evidence that it conflicts with a demonstrably applicable requirement.
- **Implicit expectations count.** Look for consequences the developer would reasonably recognize as wrong even if they never considered the particular circumstances. A supported workflow can depend on behavior that its original author never promised. Establish what actually breaks before treating that dependency as an obligation.
- **Presume coherent intentions while challenging the implementation.** Seek a credible reading that reconciles apparent conflicts. Deliberately choosing a mechanism does not imply accepting every consequence it produces.
- **Generate hypotheses freely and accept them cautiously.** For each candidate that depends on inferred intent, try to explain why the behavior might be deliberate. Seek evidence that distinguishes credible alternatives. A merely imaginable excuse carries as little weight as a merely imaginable requirement.

## Proposed review procedure

### 1. Reconstruct only the behavior at stake

For each material change, identify the affected operation, who relies on it, and which outcomes appear required under which conditions. Include relevant exceptions and guarantees that appear to survive the change. Keep this working model internal, provisional, and small enough to revise as evidence emerges.

Start with the requested snapshot and its immediate context. A caller can reveal an unstated dependency. A documented example can reveal an exception. A test can show which outcome someone expected. The implementation under review establishes what happens, but cannot by itself settle whether that outcome is right.

### 2. Challenge the interpretation as well as the code

Construct a supported scenario in which the implementation appears to violate an expectation. Then ask what makes that outcome wrong for this software. If the answer rests on an inference, consider the strongest credible intentional explanation. Check whether a deliberate change, narrower rule, obsolete expectation, or unfinished decision accounts for the apparent conflict.

When two interpretations survive, find the smallest case where they predict different outcomes. Seek evidence about that case. For example, successful imports where every customer has a unique email tell us little about whether identity follows email or customer ID. Two supported customers sharing one address would distinguish the rules. Look for an applicable example or consumer establishing how those customers should be treated. Running the importer alone reveals which rule it implements.

Weigh evidence by its authority, directness, specificity, currency, and independence. A current exception may qualify a general rule. Several tests and comments copied from the same implementation may repeat one mistaken assumption. An old caller may still represent a supported workflow. Consult history selectively when the sequence of changes could resolve a material ambiguity.

### 3. Report the narrowest conclusion the evidence supports

| Evidence | Review outcome |
|---|---|
| A credible trigger causes the software to violate an established expectation. | Report the implementation defect, its consequence, and the causal mechanism. |
| Two parts of a supported workflow must agree and demonstrably disagree. | Report the inconsistency. Leave the choice of which side should change to the developer. |
| An expressed intention conflicts with an independently established, applicable requirement. | Identify an **intent discrepancy** separately. Explain the conflict and why the requirement applies. The developer decides how to resolve it. |
| The outcome depends on an unresolved choice and no independent failure is established. | Omit the candidate. Mention uncertainty only if it materially limits the review. |

Keep the reasoning internal except for the evidence needed to understand the finding. Preserve the [communication guidance](borrowing-brilliance-report.md). A clean review needs no account of rejected hypotheses.

## Worked example

A query loses its explicit ordering. A dashboard labels the first result “Latest transaction.” The change has no accompanying explanation.

The dashboard establishes an expectation about what the user sees. It does not establish that the query must always return sorted results. Check whether the dashboard sorts elsewhere, whether another guarantee supplies the order, and whether the supported query can return an older transaction first. Look for evidence that the dashboard's intended meaning changed.

If the dashboard still promises the latest transaction and can now display an older one, the finding is **“The dashboard can show an older transaction as the latest.”** Explain how the first row reaches that display. The reviewer need not infer the purpose of the query change or decide where ordering belongs.

If the dashboard independently selects the newest transaction and no other supported behavior depends on ordering, this evidence no longer establishes a defect. The removed ordering alone is insufficient.

## Keeping routine reviews economical

Use the immediate evidence when the expected behavior is clear. Spend additional effort where a plausible alternative would change the finding. Prefer one distinguishing example over more examples that fit every interpretation. Stop when the conclusion is supported, the candidate is disproved, or further investigation is unlikely to resolve the ambiguity. The six fields below supply ideas for a single investigation, with no need for six review passes.

## What each field contributed

These sources describe practices and research in their own settings. Their transfer to AI review remains a hypothesis.

| Field and source | Mechanism borrowed and limit |
|---|---|
| [Fiction editing](https://www.ciep.uk/resource/fiction-style-sheets.html) | Editors track facts and timelines across a manuscript. A compact behavioral model may expose contradictions across components while leaving their resolution open. |
| [Surrogate decision-making](https://code-medical-ethics.ama-assn.org/ethics-opinions/decisions-adult-patients-who-lack-capacity) and [preference projection](https://pubmed.ncbi.nlm.nih.gov/18566485/) | Separate another person's likely wishes from one's own view of the best outcome. A reviewer can abstain when the evidence runs out. |
| [Contract interpretation, UNIDROIT Chapter 4](https://www.unidroit.org/instruments/commercial-contracts/unidroit-principles-2010/chapter-4/) | Read provisions together, consider context and specific exceptions, and distinguish interpretation from supplying an omitted term. The developer owns unresolved choices. |
| [Art conservation, MoMA archival comparison](https://www.moma.org/explore/inside_out/2013/02/22/momas-jackson-pollock-conservation-project-one-number-31-1950-characterizing-the-paint-surface-part-1-the-archival-record/) and [analysis of process](https://www.moma.org/explore/inside_out/2013/04/17/momas-jackson-pollock-conservation-project-insight-into-the-artists-process/) | Reconstruct how surprising features appeared. History helps distinguish revisions from accidents, but earlier behavior has no automatic priority. |
| [Scenario-based requirements inference](https://ics.uci.edu/~taylor/ICS221/papers/e1089.pdf) | Expected and excluded scenarios constrain generalizations. Seek distinguishing cases and validate the inference independently. |
| [Archaeological use-wear analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3761603/) | Traces of use can reveal function. In software, trace what consumers rely on and verify that the affected use remains supported. |

## Next exploration

**Recall** concerns how to discover consequential defects, including subtle ones, while preserving precision. A promising starting point is [obstacle analysis](https://research.dial.uclouvain.be/entities/publication/de49727c-3abf-4113-8b8d-8b24334e4f7e). Given an established behavioral goal, what credible conditions could prevent it from being achieved? Convergence and execution efficiency follow recall.
