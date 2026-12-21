# Skills

Shared skills for Claude Code, Codex, Gemini CLI, and Antigravity.

## Categories at a glance

```text
skills/
  work-items/        # .work-items/ project workflow and tracking
  development/       # code review and technical spikes
  thinking/          # ideation, refinement, and qualitative quality rubrics
  prompting/         # refining goals, upgrading draft prompts (depth, range, unreasonable reframes), and blind triangle testing
  session-steering/  # live conversation repair and thread re-orientation
  documentation/     # synthesizing discussions, product briefs, and researched writing
  meta/              # creating skills and writing instructions for agents
scripts/
  install.sh         # one-time setup per machine
  update.sh          # pull latest + refresh copies and remove retired skills
```

### Category boundaries

- **[`work-items/`](skills/work-items/):** Setting up and running the `.work-items/` conversational tracking workflow. Works standalone; pairs well with `thinking/` (`define-rubric`, `flesh-out`, `workshop`) and `documentation/` (`document-this`).
- **[`development/`](skills/development/):** Code-level review and pre-build technical spike discovery/specification. For work-item tracking, see `work-items/`.
- **[`thinking/`](skills/thinking/):** Problem framing, cross-domain analogies, outside-discipline methods, iterative idea refinement, and defining qualitative rubrics. For upgrading a draft prompt, see `prompting/`; for product brief documents, see `documentation/`.
- **[`prompting/`](skills/prompting/):** Collaboratively refining goals before prompt crafting, rewriting draft prompts to be more ambitious along depth, cross-disciplinary range, or concrete unreasonable reframes, and blindly triangle-testing prompt or skill edits. For live mid-thread steering, see `session-steering/`; for persistent agent instructions (`SKILL.md`, `AGENTS.md`), see `meta/`.
- **[`session-steering/`](skills/session-steering/):** Steering live human–agent threads—clarifying ambiguity, resetting a misfire, or re-orienting on a paused thread. For loading a specific tracked work item, see `work-items/`.
- **[`documentation/`](skills/documentation/):** Turning discussions, interviews, or research into durable human-facing documents and long-form writing. For agent-facing instruction docs (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`), see `meta/`.
- **[`meta/`](skills/meta/):** Authoring agent skills and writing reliable instructions consumed by AI agents.

## Skill catalog

### `work-items/`
- [`setup-project`](skills/work-items/setup-project/SKILL.md) — Initialize or repair `.work-items/workflow.md`, root `WORK-ITEMS.md`, `.agent_context.md`, and agent pointer files.
- [`setup-workitem`](skills/work-items/setup-workitem/SKILL.md) — Register a new work item (folder + `registered` index row, no premature docs).
- [`load-workitem`](skills/work-items/load-workitem/SKILL.md) — Focus the conversation on a tracked work item and load its saved docs into context.
- [`list-open-workitems`](skills/work-items/list-open-workitems/SKILL.md) — List all non-complete work items with their canonical statuses and folder links.
- [`update-workitem`](skills/work-items/update-workitem/SKILL.md) — Save rubrics, evaluations, ideas, intents, plans, or progress and keep tracking statuses in sync.

### `development/`
- [`correctness-review`](skills/development/correctness-review/SKILL.md) — Review staged or changed code strictly for real, validated correctness bugs without modifying code.
- [`find-spikes`](skills/development/find-spikes/SKILL.md) — Surface high-uncertainty technical, design, or product risks worth investigating before committing to a build.
- [`spec-spike`](skills/development/spec-spike/SKILL.md) — Write a self-contained spike specification (`spikes/<slug>/spec.md`) for an agent to execute and document learnings.

### `thinking/`
- [`borrowing-brilliance`](skills/thinking/borrowing-brilliance/SKILL.md) — Abstract a problem and research structural analogies across near, adjacent, and far domains in a single pass.
- [`consult-disciplines`](skills/thinking/consult-disciplines/SKILL.md) — Surface real-world craft and red-team disciplines, apply their named tools and processes to a problem without roleplay, and recommend runnable checks.
- [`flesh-out`](skills/thinking/flesh-out/SKILL.md) — Challenge assumptions, simplify design, and stress-test a product or feature idea in conversation.
- [`workshop`](skills/thinking/workshop/SKILL.md) — Iteratively strengthen an idea through structured refinement rounds using qualitative dimensions.
- [`define-rubric`](skills/thinking/define-rubric/SKILL.md) — Collaboratively define distinct qualitative quality dimensions (without scores or anchors) for an idea or work item.

### `prompting/`
- [`make-prompt-unreasonable`](skills/prompting/make-prompt-unreasonable/SKILL.md) — Interview for the true goal, run `clarify-meaning`, and iteratively workshop a concrete unreasonable problem reframe with inviolable floor invariants.
- [`push-prompt-depth`](skills/prompting/push-prompt-depth/SKILL.md) — Make a draft prompt deeper rather than bigger with expert methods, rawest source material, real instruments, and an external runnable judge.
- [`push-prompt-range`](skills/prompting/push-prompt-range/SKILL.md) — Check fit, reframe into verbs while locking the floor, recruit outside craft and red-team methods without roleplay, and package bounded separate passes.
- [`refine-goal`](skills/prompting/refine-goal/SKILL.md) — Collaboratively interview the user with contrasts and an adversarial backbrief to uncover latent or higher-order goals and capture high-level intent before crafting a prompt.
- [`triangle-test`](skills/prompting/triangle-test/SKILL.md) — User-invoked blind headless triangle test (`claude`, `codex`, `agy`) for verifying whether a prompt or skill edit produces a perceptible, better behavioral change above run-to-run noise.

### `session-steering/`
- [`clarify-meaning`](skills/session-steering/clarify-meaning/SKILL.md) — Ask targeted questions about ambiguous wording in what you just said so both sides mean the same thing.
- [`wait-what`](skills/session-steering/wait-what/SKILL.md) — Stop when the agent's last message did not land and make it re-pitch clearly.
- [`where-were-we`](skills/session-steering/where-were-we/SKILL.md) — Re-orient on a paused thread or work item in ~15 seconds by reconciling chat history, work-item docs, and current repo state.

### `documentation/`
- [`document-this`](skills/documentation/document-this/SKILL.md) — Synthesize a discussion or supplied material into a durable standalone markdown document.
- [`write-product-brief`](skills/documentation/write-product-brief/SKILL.md) — Interview and draft a concise whole-product decision-filter brief with a qualitative product rubric.
- [`content-research-writer`](skills/documentation/content-research-writer/SKILL.md) — Collaborative partner for researching, outlining, citing, and drafting articles, tutorials, newsletters, or technical docs.

### `meta/`
- [`skill-creator`](skills/meta/skill-creator/SKILL.md) — Guide and tooling for creating, structuring, and validating new agent skills.
- [`writing-for-agents`](skills/meta/writing-for-agents/SKILL.md) — Craft reference for writing predictable documents consumed by agents (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`, pointer docs).

## Bootstrap a new machine

```bash
git clone https://github.com/erik-saltwell/skills.git
cd skills
./scripts/install.sh
```

By default, the installer copies skills into `~/.claude/skills`, `~/.agents/skills`
(shared by Codex and Gemini CLI, avoiding duplicate discovery), and
`~/.gemini/config/skills` (Antigravity's global location). Selecting either
Codex or Gemini installs to their shared location. Copies contain the full skill folder,
including supporting files, with source symlinks resolved so clients do not need
symlink access. Existing symlinks into this repository are migrated to copies.
It preserves existing files, directories, and symlinks owned outside this repository.
The source grouping is flattened at installation,
so skill names must be unique across groups.

Installed copies contain a `.skills-install-source` ownership marker. Repeat installs
replace managed folders completely, removing obsolete files; retired skills are
removed within the selected category or across categories for an unfiltered install.
Edit skills in this repository and rerun `install.sh` to deploy changes. Edits made
directly to managed installed copies are overwritten on the next install.

Install just one group or agent:

```bash
./scripts/install.sh --category work-items
./scripts/install.sh --agent codex --category development
./scripts/install.sh --agent antigravity
```

Set `SKILLS_INSTALL_ROOT` to a separate directory to smoke-check installation
without touching your personal skill directories.

Installation locations follow the official [Claude Code](https://code.claude.com/docs/en/skills),
[Codex](https://learn.chatgpt.com/docs/build-skills),
[Gemini CLI](https://geminicli.com/docs/cli/skills/), and
[Antigravity](https://antigravity.google/docs/skills) documentation.

## Work-items workflow

The `work-items/` skills run a lightweight, git-friendly conversational engineering workflow:

- `setup-project` creates `.work-items/workflow.md`, an empty root `WORK-ITEMS.md`,
  and `.agent_context.md` for your project-specific instructions. `CLAUDE.md` and
  `GEMINI.md` import `.agent_context.md` every turn; all three agent files point
  to the workflow for work-item activity. `AGENTS.md` directs Codex to read the
  context before starting work. Repeat setup preserves existing context, workflow customizations,
  and work items.
- `setup-workitem` creates an item folder and a `registered` master-list entry,
  without creating `item.md`, an intent, or placeholders.
- `load-workitem` selects an item as the conversation's focus and reads its saved
  documentation into context; asks which item to load when none is specified.
- `list-open-workitems` lists all items whose status is not `complete`, including
  registration-only items, with their current statuses and folder links.
- `update-workitem` saves rubrics/evaluations/ideas/intents/phased plans/progress,
  manages current-activity statuses, and lists or resumes work. Complementary skills
  such as `define-rubric`, `workshop`, `flesh-out` (`thinking/`), and `document-this`
  (`documentation/`) remain useful for the discussion and synthesis.

In a new project's AI conversation, ask `Use setup-project here`. After exploring
an idea, ask `Use update-workitem to save this idea`. You can clear context and
resume by item name. Start with `Use setup-workitem to register CSV export`, then
optionally define its quality rubric using `define-rubric`. Claude Code also supports
`/setup-project` and `/update-workitem save intent`; use the skill picker or plain
language in other clients.

The installed project workflow defines these statuses:
`registered`, `captured`, `ideating`, `fleshing-out`, `planning`, `implementing`, `complete`.
Saving preserves the current status; starting a stage updates it. All records live
under `.work-items/`, and the root table includes open and completed items with
repo-relative folder paths as both link labels and targets. Planning and
implementation use appropriate verification without creating or expanding unit tests.

## Textual MCP server

[`servers/textual-mcp/`](servers/textual-mcp/) contains a standalone MCP server for
driving Textual applications, inspecting runtime state, capturing SVG/PNG documentation
evidence, and replaying scenarios. Its README includes installation, client configuration,
and a complete demo workflow.

## Update

```bash
./scripts/update.sh
```

Updates install skills for all four agents by default, including Antigravity.
Both scripts accept the same `--agent` and `--category` filters.

## Adding a skill

1. Create a directory under `skills/<category>/<skill-name>/`
2. Add a `SKILL.md` with the skill instructions
3. Update the catalog in `README.md`
4. Run `./scripts/install.sh` (or it will be picked up on next `update.sh`)
5. Commit and push
