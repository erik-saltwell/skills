---
name: write-product-brief
description: Creates a concise whole-product brief and qualitative product rubric for personal or open-source projects through a focused, candid interview. Use when defining a new product from the ground up, clarifying a product concept into a decision-filter brief, or revising an existing product brief.
---

# Write Product Brief

Create a concise whole-product brief that serves as a **decision filter** for a personal or open-source project. The goal is to elicit, clarify, and faithfully document the concept in the user's head—while pushing back on weak assumptions and sharpening fuzzy edges—so future design, scope, and implementation choices have a clear compass.

## 1. Start from context

Start from whatever concept or material the user provides. If relevant project docs or an existing product brief are present, read them selectively before asking questions they already answer. When revising an existing brief, preserve settled decisions unless the user changes them.

If the user has not stated a product concept yet, ask what product they want to define.

## 2. Interview to sharpen the concept

Conduct a focused, proportional interview suited to a personal or open-source project:

- Ask **one high-leverage question at a time**, offering a brief working hypothesis or recommendation when useful.
- Probe what is fuzzy, contradictory, or risky; skip areas that are already clear or carry no signal for this product. Keep business-viability, monetization, and go-to-market topics out unless the user brings them up.
- **Stay faithful to the user's vision:** capture what makes their concept distinct, and distinguish settled decisions from tentative ideas rather than substituting your own product direction.
- **Push back constructively:** challenge solution-first problem statements, "everyone" audiences, hidden assumptions, and blind spots across **value** (why someone would actually use this over their current workaround), **usability**, and **feasibility**. Offer concrete simplifications or sharper framing when they help.
- **Separate problem space from solution space** before locking in boundaries:
  1. *Problem & users:* real friction, current workarounds and where they fail, primary user, and explicit non-users.
  2. *Concept & experience:* core loop, standout capabilities, and what makes the approach meaningfully different—at the capability/experience level, stopping short of UI specs, feature backlogs, or technical architecture.
  3. *Boundaries & reality:* non-goals, deliberate tradeoffs ("X over Y"), real constraints (e.g., platform, privacy/offline, solo-maintainer scope), and key risks, rabbit holes, or open questions.

**Done with interviewing when:** the product essence, problem/workarounds, target users/non-users, core concept, sharp boundaries, and key risks or open questions are clear enough to filter future decisions—without dragging out into an exhaustive checklist.

## 3. Define the qualitative product rubric

Once the concept is clear, guide the user through the **Product Rubric** inline—defining what makes *this* product great:

- Propose a small set of independent qualitative dimensions grounded in the user's intent, each with a concise description of what it values. Favor product-specific tensions over generic qualities ("fast, reliable, easy to use").
- **Test independence:** for each pair, check whether the product could be strong on one dimension and weak on the other. Merge or sharpen overlapping dimensions.
- **Keep it strictly qualitative:** assessments will be subjective judgments explained in ordinary language. Produce dimension names and descriptions only—with no numerical scores, rating scales, verbal performance levels/anchors, weights, targets, or measurable KPIs (such as MAU or churn).
- Refine with the user one consequential question at a time, letting them add, cut, merge, or reshape dimensions.

**Done with the rubric when:** the user explicitly agrees to the full set of dimension names and descriptions.

## 4. Draft, review, and save

Present the complete brief for review and ask whether to approve and save it or revise anything first.

### Brief structure

Keep the brief scannable (~5-minute read) and free of corporate filler. Include only sections that carry real signal for this product—omit empty headings:

- **Product Essence:** working name and 1–3 plain sentences stating what it is, who it's for, and the core shift it creates.
- **Problem & Current State:** the core pain or unmet need, what users do today, and where those workarounds break down.
- **Target Users & Non-Users:** who experiences the problem most acutely (secondary users only if they materially shape the product) and who the product explicitly is not for.
- **Product Concept & Core Experience:** high-level shape of the product—the core loop, standout capabilities, and key differentiators—kept above detailed UI or technical specs.
- **Product Rubric:** the approved qualitative dimensions and concise descriptions of what each values.
- **Principles & Tradeoffs** *(when relevant)*: opinionated rules of thumb ("X over Y") for resolving recurring tensions.
- **Non-Goals & Scope Boundaries:** what the product will not do, anti-features, and adjacent problems deliberately left alone.
- **Constraints** *(when relevant)*: real limits the product must live within (platform, offline/privacy, solo-maintainer bandwidth, ecosystem).
- **Assumptions, Risks & Open Questions:** what must be true for the product to work (value, usability, feasibility), known rabbit holes, and unresolved questions—kept clearly distinct from settled decisions.

### Saving

Once the user approves the brief:

- In a project workspace, confirm the destination before writing—defaulting to `docs/product-brief.md` if a `docs/` directory exists, otherwise `PRODUCT-BRIEF.md` at the repository root. Keep the whole-product brief at the project level rather than inside `.work-items/`.
- In a standalone conversation without a project workspace, leave the brief inline unless the user provides a file path.
- If the user asks to pause before approval, present or save the draft clearly marked as an unapproved draft with open decisions noted.

Confirm the saved path concisely and stop. Saving the brief does not start fleshing-out, work-item creation, planning, or implementation.
