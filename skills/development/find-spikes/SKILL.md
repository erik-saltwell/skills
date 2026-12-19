---
name: find-spikes
description: Identify high-uncertainty, high-risk problems across implementation, design, or product questions and recommend candidate spikes. Use when evaluating an idea, feature, or architecture to surface what should be investigated before committing to a build.
---

# Find Spikes

Identify hard problems with high uncertainty and high risk—where guessing wrong is costly—and recommend candidate spikes to drive out that uncertainty. Every spike exists to produce information, defined by a **question** to answer and the **risk** of leaving it unresolved.

## 1. Gather context

Start from the current discussion, supplied documents, or relevant parts of the codebase.

If a `spikes/` directory exists at the repository root, inspect its subfolders briefly so already-investigated questions are noted rather than re-suggested.

If the subject or goal is unclear, ask one concise question to establish what is being built or decided before looking for spikes.

## 2. Surface high-uncertainty, high-risk problems

Scan for consequential unknowns across three uncertainty types, skipping any that carry no real risk for this subject:

- **Implementation uncertainty:** technical feasibility, third-party API behavior or limits, performance, or platform constraints (e.g., *Does the API support async?*).
- **Design uncertainty:** UX, workflow, interaction mechanics, or failure modes that could make the feature unusable or annoying (e.g., *How do we prevent constant nagging that causes users to turn the app off?*).
- **Product uncertainty:** scope, user expectations, domain definitions, or quality criteria that determine what "good" means (e.g., *Do we need to support Java? What makes a generated comment "great," and how do we define the rubric?*).

**Filter for real risk:** keep only unknowns where being wrong would cause significant rework, a technical dead end, or a broken experience. Leave out routine implementation work, low-stakes choices, and facts answerable with a quick single-file lookup.

For each candidate spike, recommend the most fitting investigation mode:

- **Research survey:** investigate state-of-the-art techniques, literature, or established patterns.
- **Competitive / alternatives comparison:** examine how existing products, libraries, or approaches answer the question and compare tradeoffs.
- **Throwaway code experiment:** write and run minimal, disposable code to test an assumption or observe behavior.

## 3. Recommend spikes and ask what to spec

Present the candidate spikes ranked from highest to lowest risk. For each spike, state:

- **Candidate name** (short and descriptive)
- **Type & mode** (uncertainty type + recommended investigation mode)
- **Question to answer** (specific and concrete)
- **Risk if unanswered** (what breaks, stalls, or gets wasted if we guess)

Ask the user which spike(s) they want to spec out—or whether to refine, merge, or add any.

**Done when:** the ranked list of candidate spikes is presented and the user has been asked which ones to spec out. Wait for the user's selection before using `spec-spike`; do not spec out or execute spikes unprompted.
