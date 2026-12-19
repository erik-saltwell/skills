---
name: push-prompt-altitude
description: Reframe a draft prompt or task up an abstraction ladder from executing a concrete artifact to driving the downstream outcome or durable workflow. Use when raising prompt altitude, questioning whether a task is at the right level, or turning a manual deliverable into an outcome-driven loop.
---

# Push Prompt Altitude

Move a prompt up in abstraction—from executing your first guess at an artifact to achieving the outcome beyond it—while staying honest about where higher altitude stops helping or hits tooling limits. Run in a single pass once the starting task is clear.

## 1. Anchor the task and check fit

Take the draft prompt or task from the user's message or current conversation. Ask one concise clarifying question only if the task or underlying goal is missing; otherwise proceed directly.

Check whether higher altitude fits this work:
- **Strong fit:** the deliverable exists to trigger downstream understanding, decisions, or recurring action (especially work headed for a meeting or repeated loop).
- **Poor fit:** taste-driven creative work where the artifact *is* the goal, or already-ungrounded ambitions ("go make money") with no closed feedback loop.

If higher altitude is a poor fit, state why in two lines, recommend keeping the current rung (pointing to `push-prompt-depth` or `push-prompt-range` if one fits better), and stop without fabricating rungs.

*Completion criterion:* the starting task, the downstream outcome it serves, and a clear fit verdict are stated.

## 2. Build the altitude ladder

Ask *"what happens right after this deliverable lands?"* and *"what is the goal beyond the goal?"* Strip deliverable nouns ("a QBR deck", "fix this crash") into the recurring decision or invariant they exist to maintain ("catch problems early and reallocate resources", "keep the app crash-free").

Lay out **3 escalating rungs** above the starting draft (omit any rung the draft already clears):

1. **Raw-context synthesis:** Supply raw underlying material instead of a fill-in-the-blank template; ask what changed, why, and what to do.
2. **Downstream decision prep:** Ask for the highest-stakes decisions forced by the evidence, with concrete options and for/against cases.
3. **Loop redesign / human-out-of-the-loop:** Question the recurring artifact itself; design a better continuous mechanism, backtest it against history to show it would have caught issues sooner, or run a durable autonomous loop alongside the current process.

For each rung, list the **workflow unlocks** required to make it actually runnable—raw data access, connectors, version-to-commit mappings, reproduction environments, or feedback loops—and mark whether it is **viable now** or **gated on an unlock**.

*Completion criterion:* every rung states a concrete shift in goal, the exact data or environment unlocks it depends on, and its current viability.

## 3. Recommend a rung and rewrite the prompt

Select the highest **viable** rung (where the model can close the loop with current or cheaply added access) and explain in one sentence why not lower and why not higher yet.

Write a **ready-to-run prompt** for that recommended rung naming the raw inputs to supply, the decision or invariant to produce, and any historical check or parallel-run step. Put any prerequisite access or setup unlocks in a short **Before you run** list above the prompt so the prompt itself stays executable.

*Completion criterion:* the user receives one recommended rung, any prerequisite unlocks separated cleanly above it, and a copy-pasteable prompt ready to run.

## Output format

Deliver one scannable response:
- **Starting Task & Fit:** original task, underlying outcome, and fit verdict.
- **Altitude Ladder:** Rungs 1–3, each with the shifted goal, required unlocks, and viability status.
- **Recommended Rung & Rewritten Prompt:** chosen rung with one-line rationale, optional **Before you run** unlocks, and the ready-to-run prompt. Close by offering to rewrite for a different rung if the user wants to go higher or lower.

## Basis

Inspired by the Altitude section of Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/).
