<!-- planner:header · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
# Week 7 · Arduino and sound

**Mon 18 – Sun 24 Jan 2027** · Phase C: Interaction · 5 sessions (about 15 hours)

> **Goal:** Light, motion and sensors with the Arduino; visuals that listen to a room.
<!-- /planner:header -->

## Why this week matters

Half of an interactive space is physical: light that changes, a surface that moves, a sensor that notices. This week the Arduino blinks, fades, turns and measures; and TouchDesigner listens to a room, which connects back to the acoustics you calculated in week 1.

## Sessions

| Session | Do | Tasks |
|---|---|---|
| 1 | Blink your name; a fade without `delay()` | A1, A2 |
| 2 | A knob; a servo | A3, A4 |
| 3 | A distance sensor | A5 |
| 4 | Audio-reactive visuals: loudness and frequency bands | T7 |
| 5 | Three claps in three rooms; the precedent of the week; the Friday wrap-up | T7, R7 |

## Tasks

<!-- planner:tasks · generated from planner/plan.json by tools/planner.py; change the plan, not this block -->
| ID | Task | Est. | Needs | Material | Output | Priority | Status |
|---|---|---|---|---|---|---|---|
| A1 | Blink your name (ex01) | 0.5 S | — | [ex01_blink_morse.ino](../../modules/05_Output_Arduino/exercises/ex01_blink_morse/ex01_blink_morse.ino) | your name in Morse | must | to do |
| A2 | Fade without delay (ex02) | 0.5 S | A1 | [ex02_fade.ino](../../modules/05_Output_Arduino/exercises/ex02_fade/ex02_fade.ino) | a smooth fade | must | to do |
| A3 | A knob (ex03) | 0.5 S | A2 | [ex03_potentiometer.ino](../../modules/05_Output_Arduino/exercises/ex03_potentiometer/ex03_potentiometer.ino) | the knob dims the LED | must | to do |
| A4 | A servo (ex04) | 0.5 S | A3 | [ex04_servo.ino](../../modules/05_Output_Arduino/exercises/ex04_servo/ex04_servo.ino) | the knob turns the servo | must | to do |
| A5 | A distance sensor (ex05) | 0.5 S | A2 | [ex05_distance_sensor.ino](../../modules/05_Output_Arduino/exercises/ex05_distance_sensor/ex05_distance_sensor.ino) | D,<cm> in the Serial Monitor | must | to do |
| T7 | Audio-reactive, and a room's reverberation (ex02) | 1 S | [T4](../week-05_computer-vision/) | [ex02_audio_reactive.md](../../modules/04_Interaction_TouchDesigner/exercises/ex02_audio_reactive.md) | three clap screenshots | must | to do |
| R7 | Precedent of the week | 0.5 S | — | [precedent_template.md](../../modules/06_References/template/precedent_template.md) | precedent note in notes/ | should | to do |
| A9 | An idle sweep for the servo | 0.25 S | A4 | [ex04_servo.ino](../../modules/05_Output_Arduino/exercises/ex04_servo/ex04_servo.ino) | a gentle idle motion | could | to do |

**Load:** 4 of 5 sessions planned (must and should). **Progress:** 0 of 6 core tasks done, 0 of 8 in all.
<!-- /planner:tasks -->

## Done when

- each sketch does what its *done when* says;
- your visuals react to sound, and the three clap screenshots are in the logbook.

## Watch out for

- **Every LED needs a resistor.**
- **Close the Serial Monitor before uploading,** and use a USB cable that carries data.
- **More than one servo needs its own 5 V supply,** with its GND joined to the Arduino's. Size it with your power budget (P4).

## Close the week

1. Tick every finished task in the planner, so `planner/plan.json` is up to date.
2. Write your [`logbook.md`](logbook.md): the session lines, then the reflection ([template](../LOGBOOK_TEMPLATE.md), or `/logbook 7`).
3. Run `/review`, then push and open the pull request for `week-07`.
