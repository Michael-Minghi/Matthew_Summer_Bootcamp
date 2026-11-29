---
name: done
description: Check that a bootcamp task is really finished, then tick it in the planner. Use when Matthew says he has finished a task, or asks to tick one off.
argument-hint: "[task id, e.g. V2]"
disable-model-invocation: true
---

Matthew says task $ARGUMENTS is finished. Check it, then tick it.

1. Look the task up: `uv run python tools/planner.py today` shows this week's tasks; for any task, find its line in `planner/plan.json` (search for `"id": "$ARGUMENTS"`): its title, `link` (the material), `output` and `needs`.
2. Check it, the way its output says:
   - **Python exercises** (a `.py` with tests): run that exercise's tests, e.g. `uv run pytest modules/03_Input_OpenCV/exercises/tests/test_ex02_colour_tracking.py -q`. They must pass.
   - **Everything else** (TouchDesigner, Arduino, readings, the logbook): read the *done when* in the material or the week page, and ask Matthew to confirm each point. For a file it should produce (a `.toe`, a note in `notes/`), check that the file exists.
   - **Needs:** if a task it needs isn't done, say so; he decides whether to tick it anyway.
3. If the check fails, explain in plain words what's missing and offer `/hint`. Don't tick it.
4. If it passes, run `uv run python tools/planner.py done $ARGUMENTS`. Tell him which files changed (`planner/plan.json`, the week page, the figures) and suggest a commit message, such as `Tick V2: colour tracking passes its tests`. He commits.
5. Offer to add a line to the *Sessions* table of the week's `logbook.md`; add it only if he says yes.

Never tick a task he hasn't said is finished, and never change its week, effort or priority.
