---
name: logbook
description: Help Matthew write this week's logbook reflection from his session lines, his commits and his own words.
disable-model-invocation: true
argument-hint: "[week number, e.g. 5]"
---

Help Matthew write the reflection in his logbook for week $ARGUMENTS. If no week was given, find the current one with `uv run python tools/planner.py today`, or from the branch name (`week-05`).

1. Open `weeks/week-NN_slug/logbook.md` (NN with two digits). It was started from `weeks/LOGBOOK_TEMPLATE.md`.
2. Gather the facts: its *Sessions* table, the tasks ticked this week (`uv run python tools/planner.py today`), and `git log --since="8 days ago" --oneline`.
3. Ask him three short questions and wait for the answers:
   - What was the best moment this week?
   - What was hardest, or what broke, and how did you get past it?
   - What do you want to try next?
4. Draft the sections below the *Sessions* table (*Done*, *Best moment*, *What was hard*, *What I learned*, *Next week*, *Questions for Michael*) in **his** voice: first person, plain, honest and short. Build them from his answers, the session lines and the commits. Never invent experiences, opinions or feelings.
5. Show him the draft, and let him edit it before you write it into the file. Then remind him to add a screenshot or GIF to the week's `media/` folder, and to commit.
