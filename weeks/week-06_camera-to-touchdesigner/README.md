<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 6 · Camera to TouchDesigner

**Mon 11 – Sun 17 Jan 2027** · Phase C: Interaction · 5 sessions (about 15 hours)

> **Goal:** Your hand moves things in TouchDesigner: OSC from Python into the brain.
<!-- /planner:header -->

## Why this week matters

The first time the chain closes: your body moves something on screen. Python reads the camera, sends a few numbers over OSC, and TouchDesigner turns them into a picture. Plan it before you build it.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | Plan the week's build with `/plan`; then send OSC | C5, V4 |
| 2 | A pinch switch with MediaPipe | V5 |
| 3 | The TouchDesigner demo, parts A to C: your hand moves the circle | T5 |
| 4 | OSC from your own Python: your prop moves a shape | T6 |
| 5 | The precedent of the week; the Friday wrap-up (stretch: TouchDesigner talks back) | R6, T12 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| V4 | Send OSC (ex04) | 1 S | [V2](../week-05_computer-vision/), [V3](../week-05_computer-vision/) | [ex04_send_osc.py](../../modules/03_Input_OpenCV/exercises/ex04_send_osc.py) | tests pass | must | to do |
| V5 | A pinch switch (ex05) | 1 S | [V1](../week-05_computer-vision/) | [ex05_hand_pinch.py](../../modules/03_Input_OpenCV/exercises/ex05_hand_pinch.py) | tests pass | must | to do |
| C5 | Plan mode | 0.25 S | — | [ex03_plan_mode.md](../../modules/02_Claude/exercises/ex03_plan_mode.md) | the plan in the logbook | must | to do |
| T5 | Demo build, parts A to C | 1 S | [T4](../week-05_computer-vision/) | [04_Interaction_TouchDesigner/demo](../../modules/04_Interaction_TouchDesigner/demo/README.md) | bootcamp_demo.toe committed | must | to do |
| T6 | OSC from your own Python (ex03) | 1 S | V4, T5 | [ex03_osc_from_python.md](../../modules/04_Interaction_TouchDesigner/exercises/ex03_osc_from_python.md) | a screen recording | must | to do |
| R6 | Precedent of the week | 0.5 S | — | [precedent_template.md](../../modules/06_References/template/precedent_template.md) | precedent note in notes/ | should | to do |
| T12 | TouchDesigner talks back | 0.5 S | T6 | [ex03_osc_from_python.md](../../modules/04_Interaction_TouchDesigner/exercises/ex03_osc_from_python.md) | values in the OSC monitor | could | to do |

**Load:** 4.75 of 5 sessions planned (must and should). **Progress:** 0 of 5 core tasks done, 0 of 7 in all.
<!-- /planner:tasks -->

## Done when

- your hand moves and resizes the circle in `bootcamp_demo.toe`;
- your prop moves a shape that fades in and out;
- a short screen recording is in the logbook.

## Watch out for

- **Only one program can listen on a port.** Stop `tools/osc_monitor.py` before TouchDesigner needs port 7000.
- **Windows Firewall** may block TouchDesigner the first time: allow it on private networks.
- **One camera script at a time:** only one program can use the webcam.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 6`).
3. Run `/review`, then push and open the pull request for `week-06`.
