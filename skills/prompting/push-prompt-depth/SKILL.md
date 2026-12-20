---
name: push-prompt-depth
description: Rewrite a draft prompt to be deeper rather than bigger by specifying assumptions to test, rawest source material, real tools, techniques, and processes, and an external runnable judge. Use only when the user asks to make a prompt deeper.
---

# Push Prompt Depth

Push a prompt down to field-leading practitioner rigor while holding scope fixed—**deeper, not bigger**. Run in a single pass once the task scope is clear.

## 1. Lock the task scope

Take the draft prompt or task from the user's message or current conversation. If the task itself is missing, ask one concise clarifying question.

State the task boundary in one sentence naming the concrete work (verb) being deepened while holding the deliverable and scope fixed—for example, reframing a vague artifact request ("write a performance report") into the underlying work ("diagnose what drives checkout latency and report it").

If the draft is already concrete, proceed directly to Step 2. If you had to infer or reframe a vague deliverable, show the one-sentence scope and ask *"Does this look right?"* before continuing.

*Completion criterion:* the fixed task boundary names the concrete work to deepen, and any reframing is confirmed before proceeding.

## 2. Run the four-part depth diagnostic

Answer all four questions concretely for this specific task before rewriting the prompt:

1. **Assumptions to challenge and knowledge to produce:** Identify which assumed causes a top practitioner would **adversarially test** against primary evidence, and what **new knowledge or validated signal** they would produce (such as modeling, simulating, or validating on unseen/held-out data) instead of summarizing what is already known.
2. **Rawest source material:** The primary, unaggregated inputs an expert starts from (raw logs, event tables, git history, raw captures, primary specs) instead of pre-digested summaries, slides, or secondhand notes.
3. **Real tools, techniques, and processes:** List the concrete tools (databases, profilers, compilers, statistical packages, domain software), techniques, and step-by-step processes a practitioner actually executes here—replacing vocabulary cosplay or markdown-table substitutes.
4. **Outside judge:** A runnable external check (held-out validation split, benchmark, reproducer, profiler, compiler/linter, differential oracle, historical backtest) that proves the result is right independent of the model grading itself.

When the task has a measurable outcome (latency, error rate, recall, cost), propose a **demanding numeric target** treated as solvable rather than a soft "improve X" request.

*Completion criterion:* all four items name concrete domain-specific inputs, tools, or executable checks—zero generic filler ("use best practices", "be thorough", "double-check your work").

## 3. Rewrite the prompt

Write a **ready-to-run prompt** structured as an ordered step-by-step execution sequence that holds the original scope fixed and explicitly asks for:
- the rawest material to start from,
- the named tools, techniques, processes, and adversarial or unseen-data checks to run,
- the demanding target bar (when measurable), and
- verification against the named outside judge before reporting results.

If any raw input, tool, or outside judge requires access or installation the user has not mentioned yet, place those prerequisites in a short **Before you run** list above the prompt so execution does not fail silently.

*Completion criterion:* every concrete item from Step 2 is encoded directly into the rewritten prompt while keeping the original task scope intact.

## Output format

Deliver one scannable response:
- **Fixed Scope:** one sentence locking what stays constant.
- **Depth Diagnostic:** concise bullets for (1) Assumptions & new knowledge, (2) Rawest material, (3) Real tools, techniques & processes, (4) Outside judge, plus optional **Target bar**.
- **Before You Run** *(omit if none)*: access, raw data, or tooling prerequisites.
- **Rewritten Prompt:** copy-pasteable deep prompt ready to execute.

## Basis

Inspired by the Depth section and diagnostic prompt in Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/).
