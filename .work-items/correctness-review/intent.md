# Correctness review

Help developers understand where changed code departs from their intended behavior while preserving their ownership of what they build.

## Quality rubric

### Intent fidelity

The reviewer's ability to accurately reconstruct the developer's expressed and implicit intentions, faithfully judge behavior against them, and preserve the developer's ownership of what they are building.

| Dimension | What it values |
|---|---|
| **Intent discovery** | Recognizing expressed intentions, implicit assumptions, and behavioral expectations the developer would reasonably endorse despite never having consciously considered them. |
| **Interpretive accuracy** | Correctly understanding the meaning, scope, conditions, and exceptions of those intentions. |
| **Evidence judgment** | Discerning the authority, relevance, independence, and reliability of evidence, particularly when sources disagree. |
| **Epistemic restraint** | Distinguishing knowledge from reasonable inference and speculation, without inventing requirements or projecting preferences onto the developer. |
| **Intent evolution** | Accommodating incomplete, provisional, and evolving intentions as a natural part of software development, while distinguishing deliberate changes from accidental regressions. |
| **Respect for developer authority** | Preserving the developer's ownership of intent and the discovery inherent in coding. Recognizing the exceptional nature of challenging intent itself, the need for clear and demonstrable evidence, and the distinction between intent discrepancies and implementation defects. |

### Recall

The reviewer's ability to discover genuine, consequential correctness defects in changed behavior, including subtle defects and those the developer is unlikely to recognize independently.

| Dimension | What it values |
|---|---|
| **Breadth** | Discovering defects across the range of behaviors affected by a change. |
| **Depth** | Discovering subtle defects concealed by apparently correct implementations. |
| **Interaction awareness** | Discovering defects that emerge from interactions between otherwise correct components. |
| **Situational awareness** | Discovering defects that manifest only under particular inputs, operating conditions, or sequences of events. |
| **Regression awareness** | Discovering unintended damage to previously correct behavior, including behavior distant from the immediate change. |
| **Consequence sensitivity** | Recognizing consequential defects even when their immediate manifestation appears insignificant. |
| **Independence of perspective** | Discovering defects the developer is particularly unlikely to recognize because of assumptions, familiarity, or blind spots in their own mental model. |

#### Relationship to precision and convergence

Recall rewards the discovery of genuine, consequential defects. It carries no expectation that defects exist, that every defect can be discovered, or that further investigation must yield additional findings. A review that discovers no defects can be entirely successful.
