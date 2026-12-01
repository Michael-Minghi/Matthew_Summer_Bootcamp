# Weeks

> One folder per week: the plan for the week, its tasks, and your logbook

This is where you start every week. Open the folder for the current week (the dates are in the table below, or run `uv run python tools/planner.py today`) and work down its page.

<!-- planner:index · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| Week | Dates | Focus | Load | Core done |
|---|---|---|---|---|
| [0](week-00_setup/) | 30 Nov – 6 Dec | Setup | 3 of 3 S | 1 of 2 |
| [1](week-01_foundations/) | 7–13 Dec | Foundations | 3.75 of 5 S | 0 of 9 |
| [2](week-02_python-and-design/) | 14–20 Dec | Python and design | 4.5 of 5 S | 0 of 5 |
| [3](week-03_holiday-reading/) | 21–27 Dec | Holiday: reading | 2 of 2 S | 0 of 3 |
| [4](week-04_holiday-touchdesigner/) | 28 Dec – 3 Jan | Holiday: TouchDesigner | 2 of 2 S | 0 of 3 |
| [5](week-05_computer-vision/) | 4–10 Jan | Computer vision | 4.5 of 5 S | 0 of 5 |
| [6](week-06_camera-to-touchdesigner/) | 11–17 Jan | Camera to TouchDesigner | 4.75 of 5 S | 0 of 5 |
| [7](week-07_arduino-and-sound/) | 18–24 Jan | Arduino and sound | 4 of 5 S | 0 of 6 |
| [8](week-08_full-chain/) | 25–31 Jan | The full chain | 5 of 5 S | 0 of 5 |
| [9](week-09_capstone-build/) | 1–7 Feb | Capstone: build | 3.5 of 5 S | 0 of 3 |
| [10](week-10_capstone-crit/) | 8–14 Feb | Capstone: crit | 4 of 5 S | 0 of 3 |
<!-- /planner:index -->

## What's in a week folder

| File | Who writes it | What |
|---|---|---|
| `README.md` | Michael (the plan) | the week's goal, a suggested order of sessions, the task table, *done when*, and what to watch out for. The header and the task table are drawn from [`planner/plan.json`](../planner/plan.json): tick tasks in the planner, not here. |
| `logbook.md` | **you** | your record of the week: a line per session, then a short reflection on Friday. It's waiting in each week's folder, started from [`LOGBOOK_TEMPLATE.md`](LOGBOOK_TEMPLATE.md); fill it in, or let `/logbook` draft the reflection with you. |
| `media/` | you | screenshots and short GIFs for the logbook (under 5 MB each, and no people who haven't agreed to be shown) |

## How a week runs

![The weekly loop: Monday review, sessions that each end in a commit, the Friday pull request, the checks on GitHub, Michael's review and the merge, then the next Monday](../docs/figures/weekly_loop.svg)

1. **Monday review (30 min).** `git switch main`, `git pull`, `uv sync`, then a branch for the week: `git switch -c week-05`. Open the week page, and run `/today` in Claude.
2. **Sessions (about 3 hours each).** One or two tasks per session. End each one with a commit of what works, a tick in the planner, and one line in your logbook's session table.
3. **Friday wrap-up (1 hour).** Write the reflection in `logbook.md` (or run `/logbook 5`), run `/review`, push, and open a pull request. The template asks a few questions.
4. **Weekend.** Michael reviews. You answer his comments; he merges.

The routines and the rules (sessions, priorities, what to do when you fall behind) are in [the planner](../planner/README.md).

## Why keep a logbook?

Tutors and juries care about *how* you got somewhere as much as where you got: the tests, the dead ends, the decisions. Eleven short entries turn two months of work into evidence you can show. They're also how Michael (and Claude, through `/today`) knows where you are.

**Short and honest beats long and polished.** Bullet points are fine.
