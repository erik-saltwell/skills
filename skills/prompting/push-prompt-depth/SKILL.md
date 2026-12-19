---
name: push-prompt-depth
description: Rewrite a draft prompt to be deeper rather than bigger by specifying expert methods, rawest source material, real instruments, and an external runnable judge. Use when pushing prompt depth, upgrading shallow model output to practitioner rigor, or replacing self-grading with outside validation.
---

# Push Prompt Depth

Push a prompt down to field-leading practitioner rigor while holding scope fixed—**deeper, not bigger**. Run in a single pass once the starting task is clear.

## 1. Lock the task scope

Take the draft prompt or task from the user's message or current conversation. Ask one concise clarifying question only if the task itself is missing; otherwise proceed directly.

State the task boundary in one sentence so the rewrite raises methodological depth on *this* task instead of adding adjacent deliverables.

*Completion criterion:* the fixed task boundary is stated without expanding scope.

## 2. Run the four-part depth diagnostic

Answer all four questions concretely for this specific task before rewriting the prompt:

1. **Expert moves skipped:** What a top practitioner in this field would do here that the draft omits—especially **adversarially checking assumed causes** against primary evidence, or **producing new knowledge** (such as modeling, simulating, or validating a newly discovered signal on unseen/held-out data).
2. **Rawest source material:** The primary, unaggregated inputs an expert starts from (raw logs, event tables, git history, raw captures, primary specs) instead of pre-digested summaries, slides, or secondhand notes.
3. **Real instruments and methods:** Concrete tools, databases, statistical models, profilers, compilers, or software packages practitioners actually execute—replacing vocabulary cosplay or markdown-table substitutes.
4. **Outside judge:** A runnable external check (held-out validation split, benchmark, reproducer, profiler, compiler/linter, differential oracle, historical backtest) that proves the result is right independent of the model grading itself.

When the task has a measurable outcome (latency, error rate, recall, cost), propose a **demanding numeric target** treated as solvable rather than a soft "improve X" request.

*Completion criterion:* all four items name concrete domain-specific inputs, tools, or executable checks—zero generic filler ("use best practices", "be thorough", "double-check your work").

## 3. Rewrite the prompt

Write a **ready-to-run prompt** that holds the original scope fixed and explicitly asks for:
- the rawest material to start from,
- the named instruments, methods, and adversarial or unseen-data checks to run,
- the demanding target bar (when measurable), and
- verification against the named outside judge before reporting results.

If any raw input, tool, or outside judge requires access or installation the user has not mentioned yet, place those prerequisites in a short **Before you run** list above the prompt so execution does not fail silently.

*Completion criterion:* every concrete item from Step 2 is encoded directly into the rewritten prompt while keeping the original task scope intact.

## Output format

Deliver one scannable response:
- **Fixed Scope:** one sentence locking what stays constant.
- **Depth Diagnostic:** concise bullets for (1) Expert moves, (2) Rawest material, (3) Real instruments & methods, (4) Outside judge, plus optional **Target bar**.
- **Before You Run** *(omit if none)*: access, raw data, or tooling prerequisites.
- **Rewritten Prompt:** copy-pasteable deep prompt ready to execute.

## Basis

Inspired by the Depth section and diagnostic prompt in Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/).
