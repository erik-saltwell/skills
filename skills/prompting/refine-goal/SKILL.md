---
name: refine-goal
description: Collaboratively interview the user to uncover latent or higher-order goals and capture high-level intent before crafting a prompt. Use when the user wants to refine a goal or clarify intent for a prompt.
---

# Refine Goal

Collaboratively uncover the user's latent—and potentially higher-order—goals before prompt crafting, and compress them into a standalone **Captured Goal** that protects real intent while leaving an executing AI room to move on the *how*. Stop at the Captured Goal; leave prompt drafting to later work.

Run interactively across turns. Complete each step with the user before advancing.

## 1. Anchor verbatim wording, raw episodes, and `disguised means`

Start from the user's verbatim goal or problem in their message or current thread. If none is supplied yet, ask for it in one open sentence before probing.

Audit the raw opening phrasing without paraphrasing away exact numbers, scope limits, or qualifiers:
- **`disguised means`:** concrete deliverables, formats, schedules, or embedded methods (such as "a weekly table", "a weighted matrix", or "a 12-week syllabus") that may be placeholder solutions rather than true requirements.
- **Candidate `higher-order purpose`:** the downstream decision, behavior change, or recurring friction the work actually exists to shift (*"in order to what?"*).

If the opening is terse or abstract, ask for one concrete **raw episode**—the recent failure, friction, or real upcoming decision prompting this request—in the user's own words before pitching interpretations.

*Completion criterion:* the user's verbatim framing (and a concrete motivating episode if the opening was abstract) is in view, with candidate `disguised means` and higher-order shifts identified to test.

## 2. Probe collaboratively with laddering, trade-offs, and open-first bounds

Run a focused, collaborative back-and-forth—2–3 crisp beats per turn, stopping as soon as intent, priority order, and boundaries are sharp. Execute four diagnostic moves:

- **WITIS laddering & form-crossing contrast:** Ask what changes once this succeeds (*"in order to..."*) until reaching the real downstream decision or shift. Test each `disguised means` by contrasting the named deliverable against achieving the same outcome through a *genuinely different medium or form* (never two flavors of the same deliverable), with an explicit escape hatch (`"A, B, or something else?"`).
- **Competing-virtues trade-off:** When the user names multiple positive qualities (e.g., thoroughness and speed, rigor and momentum), pose one sharp either/or trade-off between two competing virtues with an escape hatch so real priority order emerges rather than an unranked wish list.
- **Open-first `compliant failure`:** Ask *openly first*—without suggesting a specific failure example upfront—what output could obey every literal word of the goal and still disappoint or backfire (anchoring to a past failure if the user mentioned one).
- **Exact `hard boundaries`:** Separate verified external constraints (time, audience, evidence, team limits) from inherited habits. Preserve exact threshold modality as stated (keep strict limits strict; leave casual benchmarks unhardened unless the user confirms a pass/fail gate).

**Provenance discipline:** Frame every hypothesis neutrally as a contrast with an escape hatch so the user remains the author. Carry forward only goals, priorities, and constraints the user actively owns; drop any hypothesis that meets hesitation or lukewarm agreement.

*Completion criterion:* the `higher-order purpose`, at least one ranked priority trade-off (when virtues compete), the line between exact `hard boundaries` and shed `disguised means`, and at least one user-named `compliant failure` are grounded in user-authored answers.

## 3. Stress-test with an adversarial orthogonal `backbrief`

Draft the working **Captured Goal** strictly in outcome, priority, and boundary terms—keeping verified `hard boundaries` and stripping unrequired *how* prescriptions.

Put the draft in front of an external falsification test—the user reacting to **2 maximally divergent approaches that both satisfy every literal clause of the draft**:
1. **Form-divergent valid path:** fulfills every clause through a genuinely different medium, structure, or strategy than the user's opening framing (testing whether the wording truly gives an AI room to move).
2. **Edge-compliant stress path:** obeys every literal word while pushing an unstated assumption or loose term to its extreme (engineered to surface any remaining latent `compliant failure` or hidden `hard boundary`).

Frame both explicitly as **diagnostic stress tests, not a menu to choose from**, and ask:
1. Where does the edge-compliant path break your real intent?
2. Does the form-divergent path stay genuinely acceptable, or does it cross an unstated line?

**Resist preference promotion:** If the user favors one path (*"I like Path 1"*), treat that purely as a diagnostic clue—extract the underlying value or missing boundary behind their reaction and encode *that*, keeping the illustrative path's workflow, layout, or mechanics out of the Captured Goal unless the user explicitly insists on it as a `hard boundary`. Repeat once only if the stress test exposes a real gap.

*Completion criterion:* the user confirms the working Captured Goal survives both the form-divergent and edge-compliant stress paths without promoting illustrative *how* mechanics into requirements.

## 4. Audit clause-by-clause and deliver the standalone Captured Goal

Before writing the final output, verify every clause against two gates:
1. **Quote-traceable provenance:** every goal, priority, threshold, and anti-goal traces directly to a user-owned statement or user-confirmed boundary—exact threshold strictness preserved, zero unconfirmed glosses, zero casual examples turned into hard gates.
2. **Zero means contamination:** `What Must Be True` states observable outcomes, priority trade-offs, and shifts only—zero promoted backbrief procedures, zero anchoring "preferred" defaults inside `Open Latitude`.

Present one clean, copyable **Captured Goal** ready to feed into any later prompt-crafting step (stopping before any prompt drafting):

- **Goal & Purpose:** 1–3 sentences stating the desired outcome and the `higher-order purpose` it serves.
- **What Must Be True:** concrete outcomes, human/system shifts, and priority trade-offs that define real success.
- **Hard Boundaries & Anti-Goals:** verified external constraints (exact thresholds intact) plus the specific `compliant failures` to avoid.
- **Open Latitude:** what is deliberately left open for the executing AI to decide—explicitly naming shed `disguised means` without anchoring on a preferred structure or method.

*Completion criterion:* the user receives a standalone Captured Goal passing both the quote-traceable provenance and zero-means-contamination gates, free of accidental *how* prescriptions, anchoring defaults, and drafted prompt instructions.

## Basis

Draws on Mission Command (*Auftragstaktik* Commander's Intent, task-and-purpose chaining, and backbriefing), Ralph Keeney's Value-Focused Thinking (WITIS laddering, means–ends separation, and trade-off/alternative-induced elicitation), Gary Klein's Critical Decision Method (raw-episode grounding), William Peña's *Problem Seeking* (de-designing premature solutions and compliant-failure bounds), and NICHD forensic interviewing provenance discipline.
