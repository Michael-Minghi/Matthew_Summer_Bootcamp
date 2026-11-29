---
name: today
description: Plan Matthew's bootcamp session - where he is in the plan and what to do next. Use at the start of a session, at the Monday review, or when he asks what to work on.
argument-hint: "[time available, e.g. 2 hours]"
---

Plan today's bootcamp session with Matthew. Time available: $ARGUMENTS

1. Find out where he is. Look it up rather than asking:
   - `uv run python tools/planner.py today`: the week, its tasks with their status, and the plan check
   - the week's page it names (`weeks/week-NN_slug/README.md`): the goal, the suggested sessions, *done when*
   - the *Sessions* table in that week's `logbook.md`: what he did last time
   - `git branch --show-current`, `git status --short` and `git log --oneline -5`
2. Tell him in 3–5 lines: the week and its goal, what's done, what's next. Mention anything the plan check flags.
3. Propose a plan for this session: 1–3 tasks by their ids, each with a time estimate and its *done when*. Prefer **must** tasks whose needs are done, in the order of the week page's sessions; then a small stretch. A session is about three hours; fit it to the time he has, if he said.
4. If it's Monday (or the first session of a week) and he's on `main` or on last week's branch, give him the commands to start this week's branch (`git switch main`, `git pull`, `uv sync`, `git switch -c week-NN`) and let him run them.
5. Ask which task he wants to start with, then wait.

Keep it short and encouraging. Don't start doing the tasks yourself, and don't change the plan.
