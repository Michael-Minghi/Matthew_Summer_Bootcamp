# The planner

> The master plan, plan.json, and everything drawn from it: tick tasks off as you go

The whole bootcamp is planned in [`plan.json`](plan.json): eleven weeks, a few routines, and about sixty tasks, each with its effort, the tasks it needs, a priority and a status. Everything else about the plan is **drawn from that one file**: the task table on each [week page](../weeks/), the overview below, and the two figures. Change the plan, and they follow.

![The bootcamp's eleven weeks as a Gantt chart in four phases, each bar filled by the share of its core tasks done](figures/timeline.svg)

## Using it

| You want to… | Do this |
|---|---|
| **see and tick this week's tasks** | `uv run python tools/planner.py` opens the planner in your browser. Click *To do · Doing · Done* on a task. Press `Ctrl+C` in the terminal to stop it. |
| …from the terminal instead | `uv run python tools/planner.py today`, then `uv run python tools/planner.py done V2` (also `start`, `reopen`, `drop`) |
| …with Claude | `/today` plans a session; `/done V2` runs the task's tests first, then ticks it |
| **save your ticks** | commit `planner/plan.json` with your work. The Git hook redraws the week pages and figures in the same commit. |

Every tick changes **one line** of `plan.json` (one task per line), so Michael sees your progress in each pull request, and merges stay simple.

## The units and the rules

These come from the way Michael plans his PhD:

- **S = one session of about three hours** of focused work. A normal week has room for **5 sessions** (about 15 hours); the two holiday weeks have **2**. *Est.* is effort, not calendar time.
- **Priority:** *must* is the core of the week, and the week's progress counts only these. *Should* comes next. *Could* is a stretch goal, for when there's time.
- **Status:** *to do* → *doing* → *done*. *Dropped* means a task was taken out of the plan, which you agree with Michael.
- **Needs** says which tasks must be done first. The plan check warns when you start or finish a task before what it needs.
- **You tick; Michael plans.** Change a task's status whenever you like. Change weeks, dates and tasks (in `plan.json`) only with Michael, usually in his review of your pull request.

## The weeks

<!-- planner:overview · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| Phase | Week | Dates | Focus | Goal | Load | Core done |
|---|---|---|---|---|---|---|
| A | [0](../weeks/week-00_setup/) | 30 Nov – 6 Dec | Setup | Every tool installed and checked, and your first pull request merged. | 3 of 3 S | 1 of 2 |
| A | [1](../weeks/week-01_foundations/) | 7–13 Dec | Foundations | Work like a developer: VS Code, the terminal, Git branches, Markdown, uv; and Python up to your first class. | 3.75 of 5 S | 0 of 9 |
| A | [2](../weeks/week-02_python-and-design/) | 14–20 Dec | Python and design | From Python objects to geometry in Rhino: the auditorium demo, COMPAS and Grasshopper. | 4.5 of 5 S | 0 of 5 |
| B | [3](../weeks/week-03_holiday-reading/) | 21–27 Dec | Holiday: reading | A light week: read Levin on computer vision, analyse a precedent, start TouchDesigner's official course. | 2 of 2 S | 0 of 3 |
| B | [4](../weeks/week-04_holiday-touchdesigner/) | 28 Dec – 3 Jan | Holiday: TouchDesigner | A light week: a second reading and precedent, and TouchDesigner's CHOPs. | 2 of 2 S | 0 of 3 |
| C | [5](../weeks/week-05_computer-vision/) | 4–10 Jan | Computer vision | Turn a webcam image into a few meaningful numbers: colour, motion, presence. | 4.5 of 5 S | 0 of 5 |
| C | [6](../weeks/week-06_camera-to-touchdesigner/) | 11–17 Jan | Camera to TouchDesigner | Your hand moves things in TouchDesigner: OSC from Python into the brain. | 4.75 of 5 S | 0 of 5 |
| C | [7](../weeks/week-07_arduino-and-sound/) | 18–24 Jan | Arduino and sound | Light, motion and sensors with the Arduino; visuals that listen to a room. | 4 of 5 S | 0 of 6 |
| C | [8](../weeks/week-08_full-chain/) | 25–31 Jan | The full chain | Camera to TouchDesigner to Arduino and back: a louvre that reacts to people, and a show run by cues. | 5 of 5 S | 0 of 5 |
| D | [9](../weeks/week-09_capstone-build/) | 1–7 Feb | Capstone: build | A proposal agreed with Michael, then the ugliest version of your capstone that works end to end. | 3.5 of 5 S | 0 of 3 |
| D | [10](../weeks/week-10_capstone-crit/) | 8–14 Feb | Capstone: crit | Make it good, test it with two people, document it, and present it at the crit. | 4 of 5 S | 0 of 3 |

**1 of 63 tasks done.** 63 tasks in the plan; 49 must, 7 should, 7 could.
<!-- /planner:overview -->

| Phase | What it's for |
|---|---|
| **A · Foundations** | how to work (VS Code, Git, uv, Claude), and Python for design |
| **B · Holidays** | two light weeks: read, look at precedents, learn TouchDesigner's basics |
| **C · Interaction** | the senses, the brain and the hands: camera → TouchDesigner → Arduino |
| **D · Capstone** | one responsive space, built, tested and presented |

![Every task as a dot in a grid of the eight tracks against the eleven weeks: filled when done, half filled while in progress, open when still to do](figures/tracks.svg)

## The rhythm

The same few routines every week. They aren't tasks: they're how a week runs.

<!-- planner:routines · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| Routine | When | Who | Time | What |
|---|---|---|---|---|
| **Monday review** | Monday, first thing | Matthew | 30 min | Pull main, start the week's branch, run /today, plan the sessions. |
| **End of every session** | after each session | Matthew | 10 min | Commit what works, tick finished tasks, add a line to the logbook's session table. |
| **Friday wrap-up** | Friday, last session | Matthew | 60 min | Write the logbook reflection, run /review, push, open the pull request. |
| **Weekly review** | the weekend | Michael | 45 min | Review the pull request, comment, merge; adjust next week if needed. |
<!-- /planner:routines -->

![The weekly loop: Monday review, sessions that each end in a commit, the Friday pull request, the checks on GitHub, Michael's review and the merge, then the next Monday](../docs/figures/weekly_loop.svg)

## The plan check

The planner, `tools/planner.py today` and `/today` warn you when:

- a week is planned for more sessions than it has (the *Sessions planned* meter turns orange);
- a task needs another one that comes later in the plan;
- a task is in progress or done before a task it needs is done;
- a *must* task is still open after its week has ended.

## If you fall behind

It will happen. Something breaks, or a week is busier than planned. Then:

1. **Do the week's must tasks first.** Let *should* and *could* go.
2. **Keep the rhythm.** Still write the logbook and open the Friday pull request, even with less done. Say in it what slipped.
3. **Don't move dates yourself.** Michael moves tasks to a later week, or drops them, in his review. The holiday weeks and the buffer after week 10 are there for this.
4. **Never skip a week's last step for the next week's first.** The order of the *needs* matters more than the dates.

## Files

| File | What |
|---|---|
| [`plan.json`](plan.json) | the master plan, one record per line. VS Code checks it against the schema as you type. |
| [`plan.schema.json`](plan.schema.json) | the rules for `plan.json`: which fields, which values |
| `figures/` | `timeline.svg` and `tracks.svg`, drawn from the plan in the style of [`docs/figures`](../docs/figures/README.md) |
| [`../tools/planner.py`](../tools/planner.py) | the planner: the browser page, `today`, `done`, `update`, `check` |
