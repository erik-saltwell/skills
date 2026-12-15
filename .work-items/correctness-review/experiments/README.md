# Correctness review experiment record

Read the [findings and decisions](../evaluations.md) first. These records preserve the inputs and outputs of a December 14, 2026 exploration. [Candidate H](H.md) was subsequently [deployed for manual testing](../item.md).

## Reading the record

[Runs](runs.json) is keyed by run number. Each entry contains the model, elapsed seconds between session start and completion, the request, shell command previews and the final response. Command previews retain the first line up to 250 characters. A shell call can bundle multiple reads. Times include project instructions, tool use and writing. Some sessions overlapped. Token usage, cost and developer reading time were unavailable. Runs 35–37 reached the provider usage limit and produced no review. Their retries are 38–40.

[Inputs](inputs.json) holds the original named request files, alternate instructions and small source examples as strings to keep the evidence separate from active skills and programs. For replay, materialize each entry as a file of that name in a scratch copy of this directory. Preserve the named files alongside it. The original prompt is [A](../INITIIAL_SKILL.md) at b3ff512. [B](B.md) reproduces the [plan](../plan.md) with A's metadata. [C](C.md), [G](G.md) and [H](H.md) preserve the later prompts. The [chronological notes](notes.md) record the expected behavior and revisions. Instructions and supplied cases were visible to the reviewers. The notes and later fixes were excluded from their requests.

| Run | Prompt or role in order | Material |
|---|---|---|
| 1–6 | A B, B A, A B | p1, p2, p3 separately |
| 7–9 | A B I | intent-cases |
| 10–12 | D B A | discovery |
| 13–15 | A B E | cost, common.py, K.py, R.py, optional replay.py |
| 16–18 | F B A | history + checkpoints |
| 19–20 | B B | history + recent, history + fresh |
| 21–23 | writer1, writer2, writer3 | facts |
| 24–26 | readers | titles0 then full0, similarly 1 and 2 |
| 27–34 | A C ordinary B B G C A | historical |
| 38–40 | C G B | second |
| 41–47 | J C K G L M H | staged and [fixture five](five.md) |
| 48–49 | H G | limits and [fixture six](six.md) |
| 50 | assessor | Shuffled reports listed in the [notes](notes.md#final-comparison-and-audit), with verified facts in the recorded request |
| 51–53 | H | historical, history + checkpoints, second |

One session per run, same Codex model and high reasoning effort. Multiple cases in a packet share the session. I saw the results as they arrived. Each reviewer received only its own assignment. Only the extra assessment in 50 hid prompt labels. Its input was assembled from the listed final responses, each preceded by its letter and case family. The communication study rotated technical, consequence-first and separately edited reports across P/M/T respectively, starting each reader one position later. Each saw a given defect only once before seeing its full explanation.

## Reconstructing source comparisons

The absolute scratch paths in the raw records identify what reviewers saw. They are temporary and unsuitable as live links. Use an empty scratch directory, substituting its path in requests. Historical inputs were read-only source extracts. For each row, extract the specified target files with Git archive and place the diff from the target's first parent to the target for the stated scope in source.diff in the numbered folder. No commit messages or later revisions go in those folders.

| Folder | Repository and target | Extracted paths and scope |
|---|---|---|
| one | TableSage 196b7fbf4c730b7b0151c30d5b469bd801a4d772 | apps/tablesage-tui/src, diff of Python files only |
| two | TableSage 35d0c9e1255506f4b7d874d68a74194f041ba3ea | apps/tablesage-tui/src and packages/tablesage-application/src, diff only tablesage_application/__init__.py |
| three | skills bb27e6da7315a7b1065806a5a1b0a28959889bf8 | scripts, diff only scripts/install.sh |
| four | TableSage b2753751df5839a098f374a1511fa29ec4fd7d10 | apps/tablesage-tui/src, diff only tablesage_tui/screens/campaigns.py |

The evaluator added packages/tablesage-model/src to four for direct verification after 38–40. It was present for 53. The first three historical folders were unchanged for repeats. A source listing could include other scratch folders as the experiment progressed. The separate import check used temporary archives with the model, tools and application packages. The deployment check used temporary source and installation roots. Other projects' source trees are deliberately excluded from this record.

For five and six, initialize separate disposable repositories. Save the listed HEAD contents with a final newline, commit that fixture only, apply the first diff to the index and working tree, then apply the second to the working tree alone. The Git tree IDs below verify the comparison independent of commit metadata.

| Fixture | HEAD tree | Index tree |
|---|---|---|
| five | 770424ca967c61f6032136faf0ea321eff890ed4 | 64d56675b7909c74f98654ccd1c51a03bcc995a8 |
| six | a81f9dce26006d21d61ee4fe5937dd38b6cf5d34 | 8e0f65f65bfdd6ad06d537e2834c1c71745d92db |
