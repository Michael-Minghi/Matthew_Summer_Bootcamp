<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 8 · The full chain

**Mon 25 – Sun 31 Jan 2027** · Phase C: Interaction · 5 sessions (about 15 hours)

> **Goal:** Camera to TouchDesigner to Arduino and back: a louvre that reacts to people, and a show run by cues.
<!-- /planner:header -->

## Why this week matters

Everything connects: camera to TouchDesigner to Arduino, and the Arduino's sensors back again. By Friday a louvre opens when someone comes near, and a small show runs from cues, like a lighting desk. It's your first piece of responsive architecture, and the rehearsal for the capstone.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | The serial bridge, by hand and from Python; then Python moves a servo | A8, A6 |
| 2 | The TouchDesigner demo, parts D and E | T8 |
| 3 | A louvre that reacts to people | T9 |
| 4 | A cue system | T10 |
| 5 | The precedent of the week; choose your capstone flavour; the Friday wrap-up (stretch: projection mapping, the LED strip) | R8, T11, A7 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| A8 | The serial bridge (demo) | 0.5 S | [A4](../week-07_arduino-and-sound/), [A5](../week-07_arduino-and-sound/) | [05_Output_Arduino/demo](../../modules/05_Output_Arduino/demo/README.md) | LED and servo answer L and S | must | to do |
| A6 | Python moves a servo (ex06) | 1 S | A8, [V5](../week-06_camera-to-touchdesigner/) | [ex06_python_to_arduino.md](../../modules/05_Output_Arduino/exercises/ex06_python_to_arduino.md) | the servo follows your hand | must | to do |
| T8 | Demo build, parts D and E | 1 S | [T5](../week-06_camera-to-touchdesigner/), A8 | [04_Interaction_TouchDesigner/demo](../../modules/04_Interaction_TouchDesigner/demo/README.md) | the complete chain works | must | to do |
| T9 | A louvre that reacts to people (ex04) | 1 S | T8 | [ex04_serial_to_arduino.md](../../modules/04_Interaction_TouchDesigner/exercises/ex04_serial_to_arduino.md) | a video of the louvre | must | to do |
| T10 | A cue system (ex05) | 1 S | [T5](../week-06_camera-to-touchdesigner/) | [ex05_cue_system.md](../../modules/04_Interaction_TouchDesigner/exercises/ex05_cue_system.md) | a three-cue show, recorded | must | to do |
| R8 | Precedent of the week | 0.5 S | — | [precedent_template.md](../../modules/06_References/template/precedent_template.md) | precedent note in notes/ | should | to do |
| T11 | Projection mapping onto a model (ex06) | 1 S | T10 | [ex06_projection_mapping.md](../../modules/04_Interaction_TouchDesigner/exercises/ex06_projection_mapping.md) | photos and a video | could | to do |
| A7 | An LED strip (ex07) | 1 S | A8 | [ex07_led_strip.ino](../../modules/05_Output_Arduino/exercises/ex07_led_strip/ex07_led_strip.ino) | N,0..100 lights the strip | could | to do |

**Load:** 5 of 5 sessions planned (must and should). **Progress:** 0 of 5 core tasks done, 0 of 8 in all.
<!-- /planner:tasks -->

## Done when

- the louvre reacts to people with a gentle motion, on video;
- a three-cue show is recorded;
- you've picked a capstone flavour in [`capstone/README.md`](../../capstone/README.md), because week 9 starts with the proposal.

## Watch out for

- **Monday 26 January is Australia Day.** Move that session if you need to.
- **One program per serial port.** Switch the Serial DAT's *Active* off before uploading a sketch.
- **Power.** Servos and LED strips draw more than USB can give: a separate supply, grounds joined.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 8`).
3. Run `/review`, then push and open the pull request for `week-08`.
