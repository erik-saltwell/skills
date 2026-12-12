# Product Brief Research & Proposal

Notes and reading guide for designing a whole-product brief skill.

## Agreed Context

- **Scope:** Whole-product brief (defining a product from the ground up).
- **Success criteria:** A qualitative product rubric in the style of [define-rubric](../skills/engineering/define-rubric/SKILL.md) (independent qualitative dimensions describing what success values, assessed in words—not measurable metrics like MAU or churn).
- **Interview style:** Primarily focused on eliciting, clarifying, and documenting the concept already in the user's head, while pushing back on assumptions and offering critiques or suggestions for improvement.

---

## What Makes a Great Whole-Product Brief

Across major product-definition frameworks, a strong early product document does one job: **create sharp alignment on the *Why*, *Who*, *What*, and *What Not* before anyone commits to detailed specs, features, or architecture.**

A great whole-product brief is **a decision filter, not a wish list**. When a future feature idea, UX tradeoff, or architectural choice comes up, the brief should help answer: *Does this serve our user? Does it fit the product's identity? Does it move us toward what our rubric values—or violate a non-goal?*

Key qualities:
1. **Separates Problem Space from Solution Space.** If you replace your first UI idea tomorrow, the problem, audience, and rubric should still hold.
2. **Has sharp edges.** Naming who it is *not* for and what it *won't* do creates more clarity than listing twenty features.
3. **Captures the product's point of view.** The difference between a generic tool and a great product is usually 3–5 opinionated tradeoffs.
4. **Is honest about uncertainty.** Naming assumptions, risks, and open questions turns the brief from a sales pitch into a working foundation.
5. **Stays concise and durable.** Short enough to read in ~5 minutes, high-level enough that it does not rot every time the implementation evolves.

---

## Do's and Don'ts

### Do
- **Anchor the problem in real behavior and current workarounds.** What do people do *today*, and where does it break down?
- **Name a concrete primary user** (and explicitly exclude anti-personas).
- **Describe the solution at the capability / experience level**—the core loop and value delivered, not screens, buttons, or tech stacks.
- **Make tradeoffs explicit** ("We optimize for X even at the cost of Y").
- **Make the qualitative rubric specific to *this* product**—distinct dimensions capturing real tensions, not generic boilerplate.
- **Record assumptions, risks, and open questions plainly**, keeping settled decisions distinct from tentative ideas.
- **Omit empty sections.** Only include sections that carry real signal for this product.

### Don't
- **Don't turn it into a PRD or feature backlog.** A brief frames the product; it should not pre-spec every workflow.
- **Don't smuggle the solution into the problem statement** (e.g., *"Users need an AI-powered dashboard"* instead of the underlying friction).
- **Don't write a "kitchen sink" brief** trying to serve everyone or solve five unrelated problems at once.
- **Don't include generic rubric dimensions** like *"fast, reliable, easy to use"* unless you specify what that uniquely means here.
- **Don't treat it like marketing copy.** Hiding weaknesses, risks, or hard tradeoffs makes the brief useless as a thinking tool.
- **Don't force corporate filler** (revenue models, TAM, GTM plans, competitive matrices) unless they actually shape or constrain the product.

---

## Recommended Structural Elements

Ordered from *Why* → *Who* → *What* → *What Good Looks Like* → *Boundaries & Reality*:

1. **Product Essence (Summary)**
   - Working name and a 1–3 sentence pitch: what the product is, who it is for, and the core shift it creates.
   - *Why:* Forces clarity. If you cannot explain the product in three plain sentences, the concept is still fuzzy.

2. **Problem & Current State**
   - The core pain, friction, or unmet need.
   - What users currently do instead (workarounds, spreadsheets, competing tools, doing nothing) and why those fall short.
   - *Why:* Keeps the brief grounded in reality rather than a solution looking for a problem.

3. **Target Users (and Non-Users)**
   - Who experiences this problem most acutely (primary user, plus secondary users only if they materially affect the product).
   - Who this product is explicitly *not* built for.
   - *Why:* "Everyone" destroys product focus; naming non-users prevents future scope drift.

4. **Product Concept & Core Experience**
   - High-level shape of the product: the core loop, key capabilities, and what the experience feels like when it works.
   - What makes this approach meaningfully different from existing alternatives.
   - *Why:* Connects the problem to a concrete, shared mental model without prematurely becoming a spec.

5. **Product Rubric (Qualitative Dimensions of Success)**
   - A small set of independent qualitative dimensions describing what *great* looks like for this specific product—each with a concise description of what it values, judged in words (no scores, scales, anchors, or metrics, matching [define-rubric](../skills/engineering/define-rubric/SKILL.md)).
   - *Why:* Acts as the brief's compass for evaluating future ideas, designs, and builds.

6. **Product Principles & Tradeoffs** *(optional, or folded into Concept/Rubric if light)*
   - Opinionated rules of thumb ("X over Y") for resolving recurring tensions.
   - *Why:* Clarifies the product's taste and priorities when two good things compete.

7. **Non-Goals & Scope Boundaries**
   - What the product explicitly will *not* do, anti-features, and adjacent problems you are deliberately leaving alone.
   - *Why:* Prevents the product from turning into a bloated Swiss Army knife.

8. **Constraints** *(include only when real constraints exist)*
   - Hard boundaries the product must respect (platform, privacy/offline-first, solo-builder bandwidth, ecosystem, legal/compliance, business model if relevant).
   - *Why:* Grounds ambition in real-world limits before design starts.

9. **Key Assumptions, Risks & Open Questions**
   - What *must be true* for this product to succeed (informed by Cagan's Four Risks: value, usability, feasibility, viability).
   - Unresolved questions that still need exploration or validation.
   - *Why:* Makes the brief honest and immediately surfaces what to investigate or de-risk next.

---

## Primer & Reading Guide: Three Frameworks to Know

These three frameworks are widely referenced in modern product management and directly inform the structure above.

### 1. Marty Cagan's Opportunity Assessment & Four Big Risks

**What it is:**
Marty Cagan (founder of Silicon Valley Product Group and author of *Inspired*) argues that most products fail not because engineering couldn't build them, but because teams built things nobody wanted. Before committing to building, he recommends two lightweight tools:

- **Opportunity Assessment:** A short set of framing questions (not a giant PRD) to decide if an idea is worth pursuing at all: *What problem are we solving? For whom? How will we know if we succeed? What alternatives exist today?*
- **The Four Big Risks:** Four lenses for spotting what could kill a product *before* writing code:
  1. **Value Risk:** Will users actually want this enough to switch from what they do today? *(Usually the hardest and most neglected risk.)*
  2. **Usability Risk:** Can users figure out how to use it without friction?
  3. **Feasibility Risk:** Can we actually build it with our skills, time, and technology?
  4. **Viability Risk:** Does it work within our broader constraints (business, legal, privacy, maintenance, ethics)?

**Why it matters for our brief:**
It keeps the brief focused on *problems and risks* rather than feature checklists, and gives the interviewer a structured way to push back on blind spots ("You're confident you can build this, but why would someone switch from their current workaround?").

**Start here:**
- Article: [Assessing Product Opportunities — SVPG](https://www.svpg.com/assessing-product-opportunities/)
- Article: [The Four Big Risks — SVPG](https://www.svpg.com/four-big-risks/)
- Article: [Lean Canvas vs. Opportunity Assessment — SVPG](https://www.svpg.com/lean-canvas-vs-opportunity-assessment/)
- Video: [Which product risk should you focus most of your efforts on mitigating? (YouTube)](https://www.youtube.com/watch?v=2nhvUZYq6AU)

---

### 2. Roman Pichler's Product Vision Board

**What it is:**
Roman Pichler (product management author and consultant, *Strategize*) created the **Product Vision Board** as a single-page canvas for whole-product strategy. It separates the high-level "North Star" from the concrete product strategy across five boxes:

1. **Vision:** The ultimate purpose and positive change the product aims to create (stable over years).
2. **Target Group:** The specific users and customers you are serving.
3. **Needs:** The core problems the product solves or benefits it delivers.
4. **Product:** The 3–5 standout capabilities that make the product what it is (not a full backlog).
5. **Business Goals:** Why the product is worthwhile to its creators/organization.

**Why it matters for our brief:**
Unlike feature briefs, Pichler's board is explicitly designed for **whole products**. It illustrates how little you actually need on one page to define a product's identity—and how important it is to keep the "Product" box to a handful of defining qualities instead of a sprawling feature list. *(For our brief, we can swap heavy "Business Goals" for your qualitative rubric and keep business/viability context optional.)*

**Start here:**
- Video (official 5-minute intro by Roman Pichler): [Product Vision Board Introduction (YouTube)](https://www.youtube.com/watch?v=rtbWVxYEgNA)
- Guide & template: [The Product Vision Board — romanpichler.com](https://www.romanpichler.com/tools/product-vision-board/)

---

### 3. Shape Up's Pitch (Ryan Singer / Basecamp)

**What it is:**
*Shape Up* is Basecamp's (37signals') free online book by Ryan Singer on how to define and ship software without endless backlogs or rigid specs. Before a team commits to building something, someone "shapes" the rough idea into a concise write-up called a **Pitch** with five ingredients:

1. **Problem:** A concrete story or friction point showing why the current status quo isn't working.
2. **Appetite:** How much time/effort this problem is worth—used as a *constraint* that shapes the solution, rather than estimating a wish list.
3. **Solution:** The core elements sketched at the right level of abstraction—concrete enough to understand, rough enough to leave room for design and engineering judgment (Singer calls these *breadboards* and *fat-marker sketches*).
4. **Rabbit Holes:** Known traps, edge cases, or technical/design landmines called out upfront so nobody wanders into them blind.
5. **No-Gos:** Things explicitly declared *out of scope* to protect focus.

**Why it matters for our brief:**
Even though a Shape Up Pitch is normally scoped to a 6-week project rather than a whole product, three of its ideas are gold for a whole-product brief: **right-level abstraction** (avoiding premature UI/engineering detail), **Rabbit Holes** (naming the tricky parts honestly), and **No-Gos** (sharp scope boundaries).

**Start here:**
- Free book chapter (quick, illustrated read): [Shape Up, Chapter 6: Write the Pitch — basecamp.com](https://basecamp.com/shapeup/1.5-chapter-06)
- Video (concise overview by Ryan Singer): [Shaping in a Nutshell — Ryan Singer (YouTube)](https://www.youtube.com/watch?v=h_8M23wVjXk)
- Video (focused specifically on pitches): [Shape Up Principle: Writing a Pitch — REWORK podcast / 37signals (YouTube)](https://www.youtube.com/watch?v=d_a-Jojd3Pc)
- Video (deeper interview): [A better way to plan, build, and ship products — Ryan Singer on Lenny's Podcast (YouTube)](https://www.youtube.com/watch?v=GF-yUANql0c)
