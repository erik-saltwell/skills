---
name: spec-spike
description: Write a self-contained spike specification in spikes/<slug>/spec.md for a chosen uncertainty so an agent can execute it and document learnings. Use after selecting a spike from find-spikes or when specifying a standalone research, comparison, or throwaway-code investigation.
---

# Spec Spike

Turn a chosen high-risk uncertainty into a self-contained spike specification at `spikes/<slug>/spec.md`. Because an agent will execute the spike directly from this document, the spec carries the question, approach, stop condition, output format, and throwaway-isolation rules.

## 1. Confirm the spike and fill gaps

Start from the selected spike (from `find-spikes` or the user's request) and relevant context. Check `spikes/` at the repository root to avoid colliding with an existing spike folder.

Run a brief interactive pass only if any of these four pieces are still fuzzy:

- The exact **question** to answer
- The **risk** or decision riding on the answer
- The **investigation mode and approach** (research survey, competitive/alternatives comparison, or throwaway code experiment)
- The **stop condition** (what counts as answered)

Ask concise, high-leverage questions with a concrete recommendation when helpful. If all four are already clear from context, write the spec directly.

## 2. Write `spikes/<slug>/spec.md`

Choose a short, descriptive lowercase hyphenated `<slug>` and write `spikes/<slug>/spec.md` at the repository root. Include only sections that carry real signal for this spike, tailored to its mode:

- **Question:** the specific, concrete question the spike must answer.
- **Risk & Context:** why this uncertainty matters, what decision depends on it, and relevant constraints or references.
- **Approach:** concrete steps suited to the spike's mode—what techniques/sources to survey, which alternatives and criteria to compare, or what minimal throwaway experiment to build and run.
- **Stop Condition:** observable evidence that the question is answered—plus a clear bound on when to stop and report remaining uncertainty—so execution stays focused on learning rather than drifting into product building.
- **Execution Guardrails:** always include these rules verbatim in spirit so the executing agent honors them:
  - Keep all spike files—spec, throwaway code, data, notes, and results—inside `spikes/<slug>/`. Leave repository production code and configuration untouched.
  - Treat all code written for this spike as **strictly throwaway**: aim solely for fast learning and reducing uncertainty, never for production quality, polish, or reuse.
  - Stop once the stop condition is met.
- **Expected Output (`spikes/<slug>/results.md`):** instruct the executing agent to document its findings in `spikes/<slug>/results.md`, covering:
  - Direct answer to the spike's question (and any remaining uncertainty)
  - Key learnings and supporting evidence (sources, comparisons, observations, or measurements)
  - Concrete recommendations and tradeoffs for the decision ahead

## 3. Report and stop

Report the path to `spikes/<slug>/spec.md` along with a brief summary of the question, approach, and stop condition.

**Done when:** `spikes/<slug>/spec.md` is written and reported to the user. Stop here—do not execute the spike unless the user explicitly asks to run it.
