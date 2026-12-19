---
name: where-were-we
description: Re-orient the user on a paused thread or work item with minimal cognitive load, reconciling conversation history against saved work-item docs and current repo state. Use when the user asks "where were we?", asks to catch up, asks where a thread or work item stands, or returns after a break.
---

# Where Were We

Get the user back into flow on a cold thread or paused work item in ~15 seconds, with enough decision-active context to act immediately and clear pointers to pull deeper detail in one move.

Stay **read-only**: inspect records, files, and git state without modifying files, changing work-item statuses, rebasing branches, or settling threads unless the user explicitly asks.

## 1. Ground in live state

Inspect three local sources before summarizing, verifying every state claim against what actually exists now:

1. **Thread context:** What problem, decision, or task was active, what was settled, and where the conversation stopped. If this is a fresh thread with no topic yet, list open items from `WORK-ITEMS.md` (or recent branches when no workflow exists) and ask which one to catch up on.
2. **Work-item records (when present):** Read `.work-items/workflow.md`, `WORK-ITEMS.md`, and the relevant `.work-items/<slug>/item.md` plus stage artifacts (`idea.md`, `intent.md`, `evaluations.md`, `plan.md`, `progress.md`). Use the repo's canonical statuses and treat saved artifacts as a handoff to verify, never as proof of code state.
3. **Workspace & repo reality:** Check `git status`, current branch vs. default branch, uncommitted edits, and recent commits touching the relevant files or modules. Confirm whether discussed or checked-off changes actually exist on disk and still fit current code.

Completion criterion: every claim about current status, built code, or remaining work is grounded in verified thread/doc/repo evidence (or explicitly marked unverified).

## 2. Triage viability and drift

Classify the thread into one upfront triage state:

- **Ready** — goal still holds and thread, work-item docs, and repo state agree.
- **Drifted** — goal still holds, but newer commits, changed files, or updated work-item docs diverge from earlier thread assumptions or progress.
- **Blocked** — progress waits on a specific user decision, unresolved ambiguity, or external dependency.
- **Done / Obsolete** — work is already complete (in `WORK-ITEMS.md` or on the default branch) or superseded by newer changes.

## 3. Build a backward-chained briefing

Determine the **Next step** first, then select past context strictly backward from it: include only the prior decisions, rationale, and constraints that causally govern *this* next move. Write concrete **retrieval cues** (specific names, chosen options, brief "why X over Y") that reactivate the user's memory rather than re-telling chronological history or dumping commit logs.

Present a single scannable Level-1 briefing using these sections (omit any section marked optional when empty):

- **Triage header (1 line):** State (`Ready` / `Drifted` / `Blocked` / `Done / Obsolete`), plus work-item name, canonical status, and clickable folder link when tracked (or current branch when untracked).
- **What this is:** One plain-English sentence on the goal/problem and why it matters.
- **Where it's at:** Present verified reality — what exists in docs and code right now, work-item stage, and any uncommitted edits or branch divergence. Reflect *current* state, superseding outdated chat claims.
- **Key context for this step** *(optional — include only what bears on the next step)*: 1–3 compact retrieval cues naming settled decisions, load-bearing rationale, or approved rubric focus that directly shape the next action or choice.
- **Watch-outs** *(optional — include only when real)*: Contradictions or drift between chat, `.work-items/`, and disk; invalidated assumptions; or hard constraints that would trip up a naive move.
- **What's left:** 1–3 concrete bullets on remaining work or open questions.
- **Next step:** One concrete action or single decision, recommendation first. If `Done / Obsolete`, recommend specific cleanup (such as marking complete via `update-workitem`, removing temp artifacts, or settling the thread with `t3_thread_organize` when in T3 Code) and wait for confirmation.
- **Pull more context (Level 2):** 1–3 high-scent pointers naming the exact deeper slice available on demand — clickable links to specific work-item docs or files, paired with concrete one-line topics (e.g., *"Ask for: rejected approaches in `idea.md`, or the diff in `src/auth.ts`"*).

## 4. Keep progressive disclosure two-level

Keep the initial reply to a single scannable screen (Level 1) and resolve any follow-up request in one direct answer (Level 2) using the exact slice requested. Surface contradictions plainly rather than smoothing them over; when saved records and conversation disagree, prioritize explicit user decisions and verified code on disk over stale checkboxes or older agent proposals.
