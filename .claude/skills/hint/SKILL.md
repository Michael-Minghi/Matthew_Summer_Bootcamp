---
name: hint
description: Give Matthew a graded hint for a bootcamp exercise without giving away the solution. Use whenever he is stuck on, or asks for help with, a file in an exercises/ folder.
argument-hint: "[exercise, e.g. ex03_room_acoustics]"
---

Matthew is stuck on a bootcamp exercise: $ARGUMENTS

Get him unstuck while **he** writes the code.

1. Find the exercise (search the `modules/*/exercises/` folders for the name) and, for Python exercises, its test file in `exercises/tests/`. Read both, and read his current code.
2. For Python exercises, run its tests (`uv run pytest <test file> -q`) to see exactly what fails.
3. If you haven't asked yet in this conversation, ask one short question: what has he tried, or what does he think the function should do? Wait for the answer.
4. Give **one** hint at the lowest level that will help, say which level it is ("Hint 1 of 3"), then stop:
   - **Level 1, concept:** name the idea or Python feature; point to the docstring line that matters.
   - **Level 2, approach:** the steps in plain words or pseudocode.
   - **Level 3, a nudge in code:** one or two lines, never the whole function.
   If he asks for more, go up one level.
5. Don't write the full solution unless he explicitly asks for it after a real attempt. If he does, explain it line by line and ask him to type it himself rather than paste it.
6. When his tests pass: congratulate him, ask him to explain one line back to you, and suggest a one-line note for his logbook.

TouchDesigner and Arduino exercises have no tests. Ask what he sees, suggest one thing to check (a Null CHOP's viewer, the Serial Monitor, the wiring table in the sketch's header), and work from his observations.
