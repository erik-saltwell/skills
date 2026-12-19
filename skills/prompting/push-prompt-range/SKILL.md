---
name: push-prompt-range
description: Upgrade a draft prompt by stripping deliverable nouns into verbs, recruiting production and red-team outside disciplines, and encoding their concrete methods without roleplay. Use when widening prompt range, escaping single-discipline blind spots, or structuring multi-discipline or adversarial agent passes.
---

# Push Prompt Range

Widen a prompt beyond its default discipline by stripping deliverable nouns into verbs, recruiting outside production and adversarial disciplines, and encoding their real working methods—never persona roleplay. Run in a single pass once the starting task is clear.

## 1. Replace deliverable nouns with verbs

Take the draft prompt or task from the user's message or current conversation. Ask one concise clarifying question only if the task is missing; otherwise proceed directly.

Rewrite the deliverable noun ("a QBR deck", "a landing page", "a migration plan") as the **concrete verbs, audience, and constraints** it must achieve (for example: *"get busy people to believe a story about cause and effect, and decide under uncertainty, in 30 minutes"*).

*Completion criterion:* the verb reframe contains no deliverable artifact noun and names the actual human or system shift plus its tightest constraint.

## 2. Assemble the crew

Treat the stakes as decisive and select **3–5 distinct outside disciplines** opened up by the verb reframe, split across two roles:

- **Production / craft disciplines (2–3):** fields whose working methods directly elevate clarity, evidence, structure, or medium (e.g., investigative journalist, editor, statistician, information architect, motion or audio designer).
- **Adversarial / red-team disciplines (1–2):** fields trained to uncover weak premises, hidden incentives, or failure modes (e.g., short seller, forensic accountant, incident investigator, QA breaker).

Omit any discipline that merely duplicates the default field already implied by the prompt.

*Completion criterion:* every chosen discipline maps to a specific verb or risk from Step 1 and brings a lens absent from the original prompt.

## 3. Extract concrete methods (zero roleplay)

For each discipline, translate it into **what that practitioner actually does**—specific research steps, evidence checks, tools, software, or failure tests—instead of voice or persona cosplay (*"run a short-seller diligence check: test whether growth depends on cherry-picked cohorts, timing shifts, or one-off channels"*, never *"write in the voice of a skeptical short seller"*).

Note any external tools, software, or data connectors those methods require.

*Completion criterion:* every entry specifies concrete actions or checks that would still make complete sense if the job title were deleted.

## 4. Package as a prompt or multi-pass plan

Choose the execution shape that keeps scrutiny honest:
- **Single upgraded prompt** when the production methods compose cleanly in one pass.
- **Multi-pass / subagent prompt set** (build pass + independent adversarial red-team pass, or parallel specialist passes + synthesis) when red-team checks would be diluted by sharing context with the author pass.

Write the **ready-to-run prompt(s)** encoding the verb-framed goal and the concrete methods directly. Put any required tools or data prerequisites in a short **Before you run** list above the prompt(s).

*Completion criterion:* every selected method from Step 3 is operationalized as concrete work inside the prompt(s), with zero persona-voice instructions.

## Output format

Deliver one scannable response:
- **Verb Reframe:** original noun → verb/audience/constraint framing.
- **Crew & Methods:** grouped into **Production** and **Adversarial / Red-Team**, each with the discipline and its concrete runnable method (plus any tool/data needs).
- **Before You Run** *(omit if none)*: tools or data access prerequisites.
- **Rewritten Prompt(s):** single ready-to-run prompt or labeled multi-pass / subagent prompts.

## Basis

Inspired by the Range section of Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) and the "nouns to verbs" reframing from Tom Kelley & Jonathan Littman's *The Art of Innovation*.
