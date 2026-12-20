---
name: make-prompt-unreasonable
description: Interactively reframe a prompt or goal into a concrete unreasonable challenge. Use when asked to make a prompt or goal unreasonable, delusional, or radical.
---

# Make Prompt Unreasonable

Reframe an existing prompt or goal into a concrete, unreasonable challenge that structurally invalidates safe incremental solutions and forces an LLM into radical problem-solving. Focus strictly on **problem reframing**; leave abstraction shifts, expert tooling, and outside disciplines to `push-prompt-altitude`, `push-prompt-depth`, and `push-prompt-range`.

Run interactively across turns. Complete each step with the user before advancing to the next.

## 1. Interview for the true goal

Start from the draft prompt, task, or problem in the user's message or current thread. If none is provided yet, ask for it before interviewing.

Conduct a focused interview (2–4 sharp questions per turn, stopping as soon as the picture is clear) to surface:
- **True underlying goal:** what actually matters if this succeeds, beneath the phrasing of the draft prompt.
- **Current baseline and `comfort path`:** the safe, textbook, or incremental solution an LLM would default to today—and *specifically* what makes that outcome mediocre. Propose your own guess at the `comfort path` for the user to react to rather than making them articulate it from scratch.
- **Hard realities vs. inherited conventions:** which limits are real external constraints and which are merely assumed trade-offs or comfortable habits.

Summarize the underlying goal, the specific `comfort path` to break, and the real vs. assumed constraints in plain language, and confirm with the user before moving on.

*Completion criterion:* the user has confirmed the underlying goal, the named `comfort path`, and which constraints are real versus assumed.

## 2. Run `clarify-meaning`

Invoke the `clarify-meaning` skill on the user's goal statement and interview answers before proposing any unreasonable reframes.

Follow `clarify-meaning` strictly to resolve consequential competing interpretations of terms the user already used (for example, whether "fast" means cold-start latency, throughput, or perceived responsiveness; whether "clean" means fewer lines, fewer concepts, or zero configuration). If `clarify-meaning` finds no consequential ambiguity, state that briefly and proceed.

*Completion criterion:* `clarify-meaning` has run and every consequential ambiguity in the user's goal and quality terms is resolved or explicitly confirmed clear.

## 3. Iteratively workshop the unreasonable goal

Make the problem **harder, not bigger**—hold scope tight instead of bolting on extra deliverables. Every candidate must **structurally invalidate the `comfort path`** so a 10–30% tweak or stylistic polish visibly fails.

### Make the target concrete (never multiply a vague adjective)

Replace vague quality escalations (such as "100x better" or "world-class," which trigger verbosity and formatting theater) with a falsifiable bar matched to the domain:
- **Quantitative / verifiable domains** (latency, code size, cost, memory, error rate): push a real metric past the threshold where incremental tuning works.
- **Qualitative / non-verifiable domains** (summarization, writing, UX, architecture clarity): anchor on one of three concrete bars:
  - **Extreme behavioral / decision test:** what a skeptical user must be able to decide or accomplish from the output under severe time or context pressure.
  - **Opposing-axis tension:** pair an extreme push on one axis with zero regression on its opposing axis (for example, 95% compression *with* zero dropped numbers or softened caveats) to block Extremal Goodhart proxy gaming.
  - **Adversarial stress case:** name the ugliest real-world input where conventional approaches reliably break.

### Forcing moves

Select the **1–2 sharpest moves** for this problem rather than stacking all four:
1. **Order-of-magnitude compression:** tighten the primary bottleneck by 10x–100x past the point where local tweaks can reach (e.g., 10s → 200ms).
2. **Subtractive / zero-X constraint:** demand radical removal while holding capability constant (e.g., delete 50% of the code, zero configuration, zero extra steps).
3. **Wall off the `comfort path`:** explicitly ban the specific first-instinct mechanism (e.g., adding a cache, a wrapper, a wizard, or topic-sentence filler) so the model must search deeper.
4. **Trade-off annihilation:** name the assumed either/or baked into the problem and require both sides simultaneously.

### Pair every stretch with a `floor`

For every candidate goal, define the inviolable **`floor`**—the concrete capabilities, accuracy guarantees, or edge cases that must remain intact so the executing model cannot reward-hack by deleting functionality, softening requirements, or gaming a metric.

### Run workshop rounds

- **Opening round:** State the confirmed goal and `comfort path`, then pitch **2–3 meaningfully distinct unreasonable candidates** using different `forcing moves`. For each candidate, state the concrete goal, its `floor`, and one line explaining why the `comfort path` cannot pass it. Ask which direction resonates, feels too tame, or misses the point.
- **Subsequent rounds:** Present four concise parts each turn:
  1. **Working unreasonable goal & `floor`:** the current accepted draft in 2–4 crisp sentences (keep discarded ideas out).
  2. **Stress check:** probe the draft honestly on three checks—*path invalidation* (could a safe incremental patch still clear it?), *scope discipline* (is it harder rather than broader?), and *cheat check* (how would a corner-cutting LLM game this bar?).
  3. **Next sharpening move:** propose one concrete tightening, swap, or `floor` upgrade—or recommend locking the goal if it is already sharp and uncheatable.
  4. **Your call:** one focused question inviting the user to keep, tighten, dial back, pivot, or lock in.

*Completion criterion:* the user explicitly approves the finalized unreasonable goal and its `floor` invariants.

## 4. Package the goal and rewritten prompt

Once the user locks the goal, deliver one clean closing response with two parts:

1. **Final Unreasonable Goal & Floor:** the approved unreasonable goal, the invalidated `comfort path`, and the inviolable `floor`.
2. **Ready-to-Run Rewritten Prompt:** a copy-pasteable prompt that encodes:
   - the concrete unreasonable goal framed explicitly as **completely reasonable and solvable** (so the executing model commits instead of negotiating the bar down),
   - any banned default mechanism(s) from the `comfort path`,
   - a brief **discard-the-obvious** beat when helpful (expose why the conventional approach fails the bar before designing from first principles),
   - the inviolable **`floor`** invariants, and
   - an **`honesty valve`**: exhaust radical, structural approaches first and keep every `floor` invariant intact; only if a demonstrable physical, mathematical, or platform ceiling blocks the exact target, prove that limit with concrete evidence and deliver the closest verified breakthrough.

Close by noting that the rewritten prompt can be composed with `push-prompt-altitude`, `push-prompt-depth`, or `push-prompt-range` if the user also wants to adjust abstraction level, expert tooling, or cross-disciplinary methods.

*Completion criterion:* the user receives the locked goal, `floor`, and a ready-to-run rewritten prompt that needs no manual patching.

## Basis

Inspired by the unreasonable-goals technique in Felix Rieseberg's [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/), Lauren Tan (`@poteto`) and TheOrcDev's "delusional prompts" framing, Locke & Latham's Goal-Setting Theory (specific difficult goals vs. vague exhortations), and Goodhart / reward-hacking safeguards for qualitative and agentic tasks.
