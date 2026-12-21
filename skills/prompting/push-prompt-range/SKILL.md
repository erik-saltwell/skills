---
name: push-prompt-range
description: Widen a draft prompt across outside disciplines. Use only when asked to push or widen a prompt's range.
---

# Push Prompt Range

Widen a prompt beyond its default discipline by reframing the job into verbs, locking its `floor`, recruiting outside craft techniques and adversarial checks without roleplay, and packaging them into separate build, red-team, and revision passes.

## 1. Check fit, reframe the job, and lock the `floor`

Take the draft prompt or task from the user's message or current conversation. Ask one concise clarifying question only if the task itself is missing.

**Check fit first:** Widening range fits multi-dimensional or high-stakes tasks where outside craft and independent scrutiny both pay off. If the task is narrow deterministic work (a single-file bug fix, a mechanical transform), trivial and easily reversible, or pure taste-driven work where outside analytical machinery harms the artifact, explain why in two lines, redirect (`push-prompt-depth`, `push-prompt-altitude`, or keeping the prompt lean), and stop.

Rewrite deliverable nouns ("a QBR deck", "a migration plan") as the concrete **verbs, audience, and human or system shift** required. When the draft is already verb-framed, sharpen the verb and tightest constraint directly instead of inventing a noun to strip.

Lock the **`floor`**: fixed external constraints (medium, deadline, length or slide cap, audience, required deliverables) and essential default-domain competence that widening range must preserve intact.

**Confirm ambiguous reframes:** If the draft is already concrete, proceed directly. If reframing required inventing a missing goal, audience, or constraint, show the one-sentence reframe and `floor`, and ask *"Does this look right?"* before continuing.

*Completion criterion:* poor fits stop early with a redirect; otherwise the verb-framed job and `floor` are stated, and any invented reframe is confirmed before continuing.

## 2. Select distinct outside disciplines

Derive every discipline fresh from Step 1's verbs, desired shift, and key risks so default clichés never get transplanted across unrelated domains.

Pick **2–4 distinct outside disciplines** split across two roles:
- **Craft / production (1–3):** fields with established techniques, working processes, structures, or tools/mediums that directly elevate how the prompt builds, designs, frames, or solves the work.
- **Adversarial / red-team (1–2):** fields with established checks that stress-test premises, expose hidden incentives, or break the artifact under edge conditions.

Keep only disciplines whose working methods materially change how the work is built or tested, without overlapping each other. Keep core default-domain competence explicitly inside the `floor` rather than dropping it or smuggling it in unattributed.

*Completion criterion:* every chosen discipline maps to a distinct verb, craft need, or risk from Step 1, brings non-overlapping techniques or checks, and leaves core `floor` competence accounted for.

## 3. Specify concrete methods, tie-breakers, and fallbacks

Translate each discipline into an executable working method—real techniques, tools, and tests, never persona voice—specifying three parts:
1. **Starting material or tools:** the primary inputs, medium, or domain software the practitioner actually works with.
2. **Working technique or test:** the concrete building process, structuring move, transformation, calculation, or stress test to execute.
3. **Concrete output or check:** the tangible artifact, structural change, evidence output, or pass/fail criterion produced.

**Resolve method collisions:** Whenever two recruited methods pull in opposite directions (such as completeness vs. length cap, strict spec vs. backwards compatibility, or banning estimates vs. forward scenarios), write an explicit **priority rule or tie-breaker**.

**Guard prerequisites:** List required tools, connectors, or datasets (marking required vs. optional), and encode a **fallback & disclosure rule** inside the prompt: work from supplied inputs, flag any missing inputs or unrun checks explicitly, and never fabricate results for checks that could not run.

*Completion criterion:* every method specifies starting material or tools, working technique or test, and concrete output or check that remain executable if the discipline title is deleted; every method conflict has a tie-breaker; every external prerequisite has a fallback rule.

## 4. Package into separate passes

Package the work as **separate passes**—Pass A builds, Pass B red-teams in a fresh context, Pass C revises (or parallel specialist passes into a synthesis pass when craft methods are heavy and independent). Separate passes keep scrutiny honest, since single-pass self-critique tends to soften findings or contradict itself. Apply four rules across the passes:

- **Keep the red-team pass blind to author reasoning:** Give Pass B only the raw inputs and Pass A's claims or artifact—never Pass A's rationale or justifications.
- **Match inputs to outputs:** Make sure every artifact, list, ID, or time window a later pass asks for is explicitly produced by an earlier pass under the same name, and keep anything marked optional truly optional.
- **Answer every finding explicitly:** In the revision pass, every red-team finding must be fixed (showing what changed), disproved with primary evidence, or carried forward in an open-risks section—never silently dropped or softened away.
- **Keep each pass bounded:** Set a clear scope and length limit per pass so it stays practical to run. For large artifacts, have the revision pass output targeted edits plus a short decision log instead of rewriting the whole document from scratch.

Put any required or optional tools and data access in a short **Before You Run** list above the prompts.

*Completion criterion:* every method, `floor` rule, tie-breaker, and fallback from Steps 1–3 is built directly into the prompts; every handoff between passes lines up; no persona-voice instructions appear.

## Output format

Once fit and reframing are confirmed, deliver one scannable response:
- **Job & `Floor`:** verb reframe plus preserved `floor` constraints and core craft.
- **Crew & Methods:** grouped into **Craft / Production** and **Adversarial / Red-Team**, each with starting material/tools, working technique or test, and concrete output or check, plus **Tie-breakers** and **Fallback rule**.
- **Before You Run** *(omit if none)*: required vs. optional tools or data prerequisites.
- **Rewritten Prompts:** labeled multi-pass / subagent prompts ready to run.

## Basis

Inspired by the Range section of Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) and the "nouns to verbs" reframing from Tom Kelley & Jonathan Littman's *The Art of Innovation*.
