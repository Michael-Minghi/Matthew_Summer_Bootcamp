<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 1 · Foundations

**Mon 7 – Sun 13 Dec 2026** · Phase A: Foundations · 5 sessions (about 15 hours)

> **Goal:** Work like a developer: VS Code, the terminal, Git branches, Markdown, uv; and Python up to your first class.
<!-- /planner:header -->

## Why this week matters

This week turns the repository from a folder you look at into a workshop you work in: the editor, the terminal, Git and Markdown, and enough Python to write your first class. Everything after this builds on these habits.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | The VS Code tour and the terminal; then ask Claude for a tour of the repo and fact-check it | F3, C2 |
| 2 | The façade grid, then the stairs. Get stuck on purpose, then climb the hint ladder with `/hint` | P1, P2, C3 |
| 3 | Markdown, then a library with `uv add` | F4, F5 |
| 4 | Room acoustics: your first class | P3 |
| 5 | A merge conflict, made and resolved; then the Friday wrap-up | F6 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| F3 | The VS Code and terminal tour | 0.25 S | [F2](../week-00_setup/) | [00_Foundations](../../modules/00_Foundations/README.md) | you can find your way around | must | to do |
| F4 | Markdown (ex03) | 0.25 S | F3 | [ex03_markdown.md](../../modules/00_Foundations/exercises/ex03_markdown.md) | a playground file | must | to do |
| F5 | Add a library with uv (ex04) | 0.25 S | F3 | [ex04_uv_add_a_library.md](../../modules/00_Foundations/exercises/ex04_uv_add_a_library.md) | rich_modules.py runs | must | to do |
| F6 | Resolve a merge conflict (ex05) | 0.5 S | F4 | [ex05_merge_conflict.md](../../modules/00_Foundations/exercises/ex05_merge_conflict.md) | a merged conflict | must | to do |
| P1 | Façade grid (ex01) | 0.5 S | — | [ex01_facade_grid.py](../../modules/01_Python/exercises/ex01_facade_grid.py) | tests pass | must | to do |
| P2 | Stairs (ex02) | 0.5 S | P1 | [ex02_stairs.py](../../modules/01_Python/exercises/ex02_stairs.py) | tests pass | must | to do |
| P3 | Room acoustics, your first class (ex03) | 1 S | P2 | [ex03_room_acoustics.py](../../modules/01_Python/exercises/ex03_room_acoustics.py) | tests pass | must | to do |
| C2 | Repo tour and fact-check | 0.25 S | [F2](../week-00_setup/) | [ex01_repo_tour.md](../../modules/02_Claude/exercises/ex01_repo_tour.md) | two lines in the logbook | must | to do |
| C3 | The hint ladder | 0.25 S | C2 | [ex02_hint_ladder.md](../../modules/02_Claude/exercises/ex02_hint_ladder.md) | a reflection in the logbook | must | to do |
| P9 | Automate the Boring Stuff: the basics | 0.5 S | — | [01_Python](../../modules/01_Python/README.md) | chapters read | could | to do |

**Load:** 3.75 of 5 sessions planned (must and should). **Progress:** 0 of 9 core tasks done, 0 of 10 in all.
<!-- /planner:tasks -->

## Done when

- `uv run pytest modules/01_Python` passes the tests of exercises 1 to 3 (the later ones still fail, which is fine);
- you've made a merge conflict and resolved it in VS Code;
- your logbook has two lines on the repo tour and a reflection on the hint ladder.

## Watch out for

- **Commit every time a test turns green**, with a message saying what works.
- **Claude is your tutor, not your ghostwriter.** Ask for hints; type every line yourself.
- **Read the error's last line first.** It usually says what's wrong.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 1`).
3. Run `/review`, then push and open the pull request for `week-01`.
