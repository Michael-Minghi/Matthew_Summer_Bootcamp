---
name: logbook
description: Help Matthew draft this week's logbook entry from his commits and his own words.
disable-model-invocation: true
argument-hint: "[week number, e.g. 3]"
---

Help Matthew write his logbook entry for week $ARGUMENTS. If no week was given, work it out from the branch name (`week-03`) or the roadmap dates in `README.md`.

1. Gather facts: `git log --since="8 days ago" --oneline`, which exercises changed, and any notes he gives you.
2. Ask him three short questions and wait for the answers:
   - What was the best moment this week?
   - What was hardest, or what broke, and how did you get past it?
   - What do you want to try next?
3. Draft `logbook/week-NN.md` (two-digit week number) from `logbook/TEMPLATE.md`, in **his** voice: first person, plain, honest and concise. Build it from his answers and the commits. Never invent experiences, opinions or feelings.
4. Show him the draft and let him edit it before you write the file. Then remind him to add a screenshot or GIF to `logbook/media/` and to commit.
