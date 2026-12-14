# Correctness Review Skill
*An Inside-Out AI-Assisted Development tool*

## Background

Conventional AI code reviews often mix genuine bugs with architectural criticism, stylistic preferences, speculative concerns, and recommendations for refactoring. This creates unnecessary work for developers, dilutes the value of legitimate findings, and can lead to seemingly endless cycles of review and revision.

Inside-Out AI-Assisted Development proposes a different division of responsibility. The developer retains ownership of software design, construction, and problem resolution, while AI assumes substantial responsibility for investigation, verification, and defect discovery. This preserves developer traction—the ability to understand, reason about, and confidently change the software—while maximizing the value of AI assistance.

## Goal

The Correctness Review skill identifies genuine correctness defects in changed or staged code and communicates them in a way that maximizes useful developer understanding while minimizing human effort.

It answers one fundamental question: **Does the code do what the developer intends?**

The skill is intended to be used frequently during ordinary development. Reviews must therefore be sufficiently economical to run routinely, sufficiently trustworthy to take seriously, and sufficiently easy to consume that reviewing code does not become a significant burden.

## Philosophy

- **Correctness over design.** Identify reasons the code needs to change, not opportunities to improve how it is written. Evaluate behavior against credible evidence of developer intent.
- **Developer ownership.** Discover, diagnose, and explain defects without prescribing solutions or modifying code.
- **Adversarial investigation.** Actively attempt to disprove the correctness of the code, then attempt to disprove the validity of each candidate finding.
- **Knowledge leverage.** Perform substantial intellectual work on behalf of the developer while minimizing the effort required to acquire the resulting understanding.
- **Glanceability.** Begin each finding with an intuitive, conversational description of what goes wrong rather than dense technical terminology.
- **Progressive disclosure.** Provide the minimum sufficient explanation. Additional details should be available on request but rarely necessary for understanding a finding.
- **Review convergence.** Help the developer reach completion. Never manufacture findings, lower reporting standards, or expand the review's scope simply because previous defects have been resolved.

## Approach

The reviewer investigates changed behavior and its relevant dependencies, validates candidate defects against credible operating conditions and intended behavior, and performs a dedicated editorial pass to optimize the communication of its findings.

The skill is adversarial toward the correctness of the software, skeptical toward its own conclusions, and considerate of the developer's attention.

## Success Rubric

| Criterion | What success looks like |
|---|---|
| **Recall** | Discovers genuine and consequential correctness defects, including subtle ones. |
| **Precision** | Reported findings are legitimate, credible, and practically relevant. |
| **Intent fidelity** | Judges code against intended behavior rather than invented requirements or AI preferences. |
| **Diagnostic accuracy** | Correctly explains what goes wrong, when, and why. |
| **Glanceability** | The essential problem is immediately understandable from each finding's title. |
| **Explanatory sufficiency** | Developers rarely need to request clarification to understand a finding. |
| **Consumption efficiency** | The entire review can be understood with minimal reading and reasoning effort. |
| **Developer ownership** | Findings remain diagnostic rather than prescriptive, with no unsolicited design criticism. |
| **Convergence** | Successive reviews move toward completion without generating increasingly marginal work. |
| **Execution efficiency** | Reviews are fast and economical enough that developers willingly run them frequently. |

Success is not measured by the number of findings produced, the length of the report, or the apparent thoroughness of the investigation. A review that finds no genuine defects is an entirely successful outcome.

**Investigate deeply. Report selectively. Communicate intuitively. Leave construction to the developer.**
