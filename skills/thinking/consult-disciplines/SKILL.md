---
name: consult-disciplines
description: Identify real-world craft and red-team disciplines with proven tools, techniques, or processes for a problem and apply their concrete methods to it without roleplay. Use when asking what disciplines could help solve or evaluate a problem, looking for rigorous methods outside the default field, or choosing runnable tests and audits.
---

# Consult Disciplines

Surface real-world disciplines that have proven tools, techniques, or processes for the problem at hand, apply their concrete methods directly to the current situation, and highlight the highest-leverage checks you can run right away. Run in a single pass once the problem is clear.

## 1. Restate the job in verbs

Take the problem, artifact, or decision from the user's message or current conversation. Ask one concise clarifying question only if the problem itself is missing; otherwise proceed directly.

Strip away the default field or deliverable label and restate the core job, audience, and tightest constraint in one sentence using concrete verbs.

*Completion criterion:* the one-sentence reframe names the real human or system shift and its tightest constraint without relying on the original deliverable noun.

## 2. Select 4–6 outside disciplines

Using the verb reframe, pick **4–6 genuinely distinct real-world disciplines** outside the obvious default field:

- **Craft / diagnostic disciplines (3–4):** fields with established, named tools, tests, protocols, or processes for solving or evaluating this class of problem.
- **Adversarial / red-team disciplines (1–2):** fields trained to falsify claims, expose blind spots, or break systems under stress.

Omit disciplines that simply repeat the default field already implied by the problem unless a specific sub-method is routinely overlooked.

*Completion criterion:* every chosen discipline brings a distinct analytical lens tied directly to a verb, tension, or risk from Step 1.

## 3. Apply named methods concretely (zero roleplay)

For each discipline, lay out two things:

1. **Named tools, techniques, or processes:** 2–3 real, established protocols, tests, instruments, or frameworks practitioners in that field actually run—no generic advice ("analyze carefully") and no persona voice or theatrical framing.
2. **Applied here:** What specifically those methods would inspect, test, or catch on *this* problem right now, pointing to concrete artifacts, seams, or assumptions from the current context.

*Completion criterion:* every entry describes executable methods and concrete findings that would still make complete sense if the discipline's job title were deleted.

## 4. Recommend 2–3 runnable next moves

Pick the **2–3 highest-leverage methods** from the list that can actually be executed right now—favoring independent checks, runnable scripts, structured audits, or blind outside-judge tests over self-grading—and state briefly how to run each one.

Wait for the user to choose before running them unless they already asked you to execute.

*Completion criterion:* each recommended move names what gets tested, what evidence it produces, and how to run it immediately.

## Output format

Deliver one scannable response:
- **Core Job (in verbs):** one-sentence reframe.
- **Craft & Diagnostic Disciplines:** numbered entries with named methods and concrete application here.
- **Adversarial / Red-Team Disciplines:** numbered entries with named methods and concrete application here.
- **Runnable Now:** 2–3 concrete tests or audits ready to execute on confirmation.

## Basis

Inspired by the Range section ("replace nouns with verbs" and "assemble the crew" without roleplay) of Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/).
