<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 5 · Computer vision

**Mon 4 – Sun 10 Jan 2027** · Phase C: Interaction · 5 sessions (about 15 hours)

> **Goal:** Turn a webcam image into a few meaningful numbers: colour, motion, presence.
<!-- /planner:header -->

## Why this week matters

A camera is the cheapest, most flexible sensor a space can have. This week you make one see: from an image, a few meaningful numbers (where the colour is, how much is moving). You also build your first TouchDesigner sketch, ready for those numbers next week.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | Camera basics; start colour tracking | V1, V2 |
| 2 | Colour tracking: masks, contours, the centre of the blob | V2 |
| 3 | Motion detection | V3 |
| 4 | A breathing room in TouchDesigner | T4 |
| 5 | Spot the bug; the precedent of the week; the Friday wrap-up | C4, R5 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| V1 | Camera basics (ex01) | 0.5 S | [P3](../week-01_foundations/) | [ex01_camera_basics.py](../../modules/03_Input_OpenCV/exercises/ex01_camera_basics.py) | runs on your webcam | must | to do |
| V2 | Colour tracking (ex02) | 1 S | V1 | [ex02_colour_tracking.py](../../modules/03_Input_OpenCV/exercises/ex02_colour_tracking.py) | tests pass | must | to do |
| V3 | Motion detection (ex03) | 1 S | V1 | [ex03_motion_detection.py](../../modules/03_Input_OpenCV/exercises/ex03_motion_detection.py) | tests pass | must | to do |
| T4 | A breathing room (ex01, part B) | 1 S | [T3](../week-04_holiday-touchdesigner/) | [ex01_fundamentals.md](../../modules/04_Interaction_TouchDesigner/exercises/ex01_fundamentals.md) | ex01_fundamentals.toe committed | must | to do |
| C4 | Spot the bug | 0.5 S | [P3](../week-01_foundations/) | [ex04_spot_the_bug.md](../../modules/02_Claude/exercises/ex04_spot_the_bug.md) | tests pass | must | to do |
| R5 | Precedent of the week | 0.5 S | — | [precedent_template.md](../../modules/06_References/template/precedent_template.md) | precedent note in notes/ | should | to do |
| V6 | Play with the presence demo | 0.5 S | V1 | [03_Input_OpenCV/demo](../../modules/03_Input_OpenCV/demo/README.md) | notes in the logbook | could | to do |

**Load:** 4.5 of 5 sessions planned (must and should). **Progress:** 0 of 5 core tasks done, 0 of 7 in all.
<!-- /planner:tasks -->

## Done when

- the tests of vision exercises 2 and 3 pass;
- `ex01_fundamentals.toe` is committed, with a screenshot in the logbook.

## Watch out for

- **No webcam, or on the train?** Add `--test-pattern` to any vision script.
- **Light changes colour.** A mask that works at noon may fail at dusk: test in the light you'll show in.
- **Privacy.** Process images live; never commit photos or videos of people without their consent.

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 5`).
3. Run `/review`, then push and open the pull request for `week-05`.
