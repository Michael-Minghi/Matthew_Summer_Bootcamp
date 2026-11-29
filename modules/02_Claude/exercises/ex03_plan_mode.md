# Exercise 3: Plan mode

**Goal:** plan a multi-step build together *before* any code changes, the way you'd agree a design strategy before drawing details.
**Time:** 30 minutes (planning only).

You're about to connect the camera to TouchDesigner (week 6). There are several moving parts: an OpenCV script, OSC messages, TouchDesigner operators. A plan saves hours.

1. In the Claude panel, type:
   > */plan I want my hand position from modules/03_Input_OpenCV/demo/hands_to_osc.py to move and resize a circle in TouchDesigner, with the pinch controlling brightness. I can do TouchDesigner steps myself if you tell me which operators to use. Mark the riskiest step.*
2. Read the plan. **Don't approve it yet.** Ask at least two questions, e.g.:
   - *Why that operator and not another?*
   - *How will I test step 2 before step 3 exists?*
   - *What happens if the hand disappears?*
3. Ask it to change one thing about the plan (e.g. add a test step with `tools/osc_test_sender.py` before the camera is involved).
4. Copy the final plan into your logbook. Then do the work, following [TouchDesigner exercise 3](../../04_Interaction_TouchDesigner/exercises/ex03_osc_from_python.md).

**Done when:** your logbook has the final plan, with notes on what went differently in practice.
