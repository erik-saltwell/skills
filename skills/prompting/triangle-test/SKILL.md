---
name: triangle-test
description: Run a blind headless triangle test to check whether a prompt or skill edit produces a real, better behavioral change above run-to-run noise.
disable-model-invocation: true
---

# Triangle Test

Empirically test whether an edit to a reusable prompt, skill, or agent instruction produces a perceptible, better behavioral change above normal LLM run-to-run variance, using isolated headless runs via `scripts/triangle_test.py`.

Check `python3 scripts/triangle_test.py --help` (and `run --help`) for exact flags instead of guessing them.

## 1. Pre-flight fit check

Confirm the target is a **reusable stochastic process** (a skill, system prompt, or recurring workflow instruction) with a concrete baseline and variant.

Redirect before spending runs if the target is the wrong fit:
- **Static artifacts** (two doc drafts, taxonomies, or designs): two identical copies of a static text make odd-one-out trivial string equality. Use a blind randomized A/B comparison instead.
- **Deterministic code or algorithms**: use runnable benchmarks, profilers, or correctness checks instead of an LLM judge.
- **One-off edits**: skip unless the user explicitly accepts the run cost (each case runs 3 generators + 1–2 judges).

*Completion criterion:* baseline, variant, and stochastic fit are confirmed (or redirected before any CLI calls).

## 2. Prepare cases, rubric, and harness roles

Create a scratch run directory (outside tracked project files, e.g., `/tmp/triangle-test-<slug>` or a gitignored scratch folder) using `triangle_test.py init`.

1. **Test cases (`cases.json`):** Write **4–6 realistic, distinct prompts** where the edit should matter, including tricky or edge cases. Avoid toy prompts or wording that leaks the edit. (`N=3` is the statistical floor—only `3/3` clears $p < 0.05$.)
2. **Rubric (`rubric.md`, optional):** Supply a concise qualitative rubric (or reuse an existing `Quality rubric` from `intent.md`) so Step 2 judges quality against what the user actually values rather than generic verbosity.
3. **Harness roles:** Run `triangle_test.py doctor` if installed CLIs are unknown. Choose `--generator`, `--discriminator`, and `--judge` from available subscription CLIs (`claude`, `codex`, `agy`).
   - Use the target harness for `--generator`.
   - Prefer a **different harness/model family for `--judge`** than `--generator` to cut same-model taste bias.
   - Pass `--workspace <dir>` only when the tested skill must read repository files (runs generators read-only; judges always stay in a sterile temp directory).

*Completion criterion:* run directory contains `baseline.md`, `variant.md`, `cases.json`, optional `rubric.md`, and confirmed harness roles.

## 3. Dry-run and execute

1. Run `triangle_test.py run <run_dir> ... --dry-run` to inspect balanced `AAB`/`ABB` triads, exact call count, and CLI commands. Confirm call budget with the user if it exceeds ~15 calls.
2. Execute without `--dry-run`. Keep concurrency modest (`--concurrency 2` by default) to respect subscription rate limits.
3. Runs are resumable on disk: if a rate limit or timeout stops a run mid-way, re-run the same command to complete only the missing slots. Add `--swap-preference` when strong position-bias defense matters.
4. Keep blinding intact: leave `secret/key.json` unread until `triangle_test.py` finishes scoring and writes `report.md`.

*Completion criterion:* `report.md` is generated (or any blocking CLI/auth failure and resume command are reported clearly).

## 4. Deliver an honest verdict

Read `<run_dir>/report.md` and present a concise decision summary:

1. **Signal vs. noise (Step 1):** Report hits/total, exact one-tailed binomial $p$-value (chance = 33%), and any `possible_cosmetic_tell` warnings.
   - If Step 1 fails to clear the gate, state plainly that the edit did not stand out above baseline variance (keep the baseline, or note that `--always-preference` can still inspect cached pairs at zero extra generation cost).
   - If cosmetic tells fired on most hits, flag that detection may reflect formatting rather than substantive improvement.
2. **Quality & preference (Step 2, if run):** Report variant vs. baseline wins (overall and on correctly detected cases) plus any order-flip ties.
3. **Human spot-check:** Link 1–2 concrete `preference/<case>/left.md` and `right.md` files (with unblinded roles) so the user can verify the behavioral difference firsthand before keeping the variant.

*Completion criterion:* clear keep, discard, or iterate recommendation grounded in both discrimination and preference results, with links to `report.md` and spot-check pairs.
