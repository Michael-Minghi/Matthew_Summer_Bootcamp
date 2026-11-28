---
name: today
description: Plan Matthew's bootcamp study session - where he is in the roadmap and what to do next. Use at the start of a session or when he asks what to work on.
argument-hint: "[time available, e.g. 2 hours]"
---

Plan today's bootcamp session with Matthew. Time available: $ARGUMENTS

1. Find out where he is. Look it up rather than asking:
   - `git branch --show-current` and `git status --short`
   - `git log --oneline -10`
   - the newest entry in `logbook/` (read it)
   - the Roadmap section of `README.md`; today's date gives the suggested week
   - the current module's tests, if it has them: `uv run pytest <module> -q`
2. Tell him in 3–5 lines: where he is, what's done this week, what's next.
3. Propose a plan for this session: 2–4 tasks, each with a time estimate and a "done when". Include one core task and one small stretch. Fit it into the time he has, if he said.
4. If he's on `main` or on an old week's branch, suggest starting this week's branch. Give the commands and let him run them.
5. Ask which task he wants to start with, then wait.

Keep it short and encouraging. Don't start doing the tasks yourself.
