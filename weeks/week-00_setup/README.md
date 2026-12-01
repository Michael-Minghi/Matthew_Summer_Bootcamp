<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 0 · Setup

**Mon 30 Nov – Sun 6 Dec 2026** · Phase A: Foundations · 3 sessions (about 9 hours)

> **Goal:** Every tool installed and checked, and your first pull request merged.
<!-- /planner:header -->

## Why this week matters

Every later week assumes the tools work. An evening lost to installing things now saves a crit lost to it later, so take it slowly, follow the steps in order, and check each one.

## Sessions

Three sessions this week. The order matters.

| Session | Do | Tasks |
|---|---|---|
| 1 | [Setup](../../docs/setup.md), steps 1 to 6: GitHub, VS Code, uv, Git, the repository on your laptop, `uv sync` and the Git hook | F1 |
| 2 | Setup, steps 7 to 12: Claude Code, conda, TouchDesigner, the Arduino IDE, Rhino, and the final check | F1 |
| 3 | Your [first branch, commit and pull request](../../modules/00_Foundations/demo/first_pull_request.md); then Claude Code 101 | F2, C1 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| F1 | Install and check every tool | 2 S | — | [setup.md](../../docs/setup.md) | check_setup.py: no [FAIL] | must | ✓ done |
| F2 | First branch, commit and pull request | 0.5 S | F1 | [first_pull_request.md](../../modules/00_Foundations/demo/first_pull_request.md) | your first PR, merged | must | to do |
| C1 | Claude Code 101 | 0.5 S | — | [02_Claude](../../modules/02_Claude/README.md) | course finished | should | to do |

**Load:** 3 of 3 sessions planned (must and should). **Progress:** 1 of 2 core tasks done, 1 of 3 in all.
<!-- /planner:tasks -->

## Done when

- `uv run python tools/check_setup.py` shows no `[FAIL]` lines;
- your first pull request is merged (it adds your notes to this week's [`logbook.md`](logbook.md));
- Claude answers *"What is this repository for?"* from the repo's own briefing.

## Watch out for

- **OneDrive.** Keep the repository in a plain folder such as `C:\Users\<you>\Code\`, not in a synced one.
- **"Not recognized"** after installing something means VS Code started before it: close every VS Code window and open it again.
- **The invitation expires after seven days.** Accept it when it arrives.
- **`uv.lock`.** If `git status` lists it as new, include it in your first commit.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 0`).
3. Run `/review`, then push and open the pull request for `week-00`.
