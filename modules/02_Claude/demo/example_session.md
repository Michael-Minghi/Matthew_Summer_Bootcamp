# Demo: an example of a good session (annotated)

*This is an illustrative example written for the bootcamp, not a recording. The real wording will differ. Look at the **shape** of the conversation.*

**Situation:** week 6. Matthew wants his colour tracker (OpenCV exercise 2) to move a circle in TouchDesigner.

---

**Matthew:** `/today 2 hours`

> 💬 *Starting with `/today` means Claude looks at the branch, commits and logbook before suggesting anything. No time wasted explaining where he is.*

**Claude:** You're on `week-06`. Exercises 2–3 of `03_Input_OpenCV` pass their tests; exercise 4 (OSC) isn't started. For two hours I'd suggest: (1) `ex04_send_osc.py` → tests passing (45 min); (2) see your values arrive in `tools/osc_monitor.py` (15 min); (3) TouchDesigner exercise 3: drive a circle from them (45 min); stretch: smooth the movement with a Lag CHOP. Which first?

**Matthew:** 1. I don't get why y has to be flipped.

> 💬 *He asks about a concept before writing code. The best question of the session.*

**Claude:** In an image, row 0 is the **top**, so pixel y grows downwards. In Rhino, TouchDesigner and most drawings, y grows **upwards**. If we sent pixels as they are, raising your hand would move the circle *down*. `1 - y / height` turns "0 at the top" into "1 at the top". Quick check: what would a pixel at the very bottom (y = height) become?

**Matthew:** 0. Ok. Let me try.

*(…15 minutes later…)*

**Matthew:** `/check 03_Input_OpenCV` (two failures in test_ex04)

**Claude:** 3 of 4 tests in `test_ex04_send_osc.py` pass. The failing one, `test_no_centre_means_not_found_and_no_position`, expects that when no object is found you send **only** `/activity` and `/prop_found`. Your function also sends `/prop_x: 0`. Want a hint?

> 💬 *Claude explained the failure without fixing it. Matthew stays in charge of his code.*

**Matthew:** no I see it. fixed. all green 🎉 now TD.

**Claude:** Nice! Before TouchDesigner: commit this step. A message like `Send prop position and activity over OSC (ex04)`. Then run `uv run python tools/osc_monitor.py` in one terminal and your script in another, and tell me what you see.

> 💬 *Commit at a working state. Then test the connection with a simple tool before opening the complicated one.*

**Matthew:** monitor shows /prop_x /prop_y /activity. TD OSC In shows nothing??

**Claude:** Two common causes. (1) Only one program can listen on a port: is `osc_monitor.py` still running on 7000? Stop it with `Ctrl+C`. (2) Windows Firewall may have blocked TouchDesigner the first time. Did a firewall pop-up appear? Check (1) first and tell me what happens.

> 💬 *Claude can't see TouchDesigner, so it asks Matthew to check one thing at a time and report back.*

**Matthew:** it was the monitor 🙃 circle moves!

**Claude:** 🎉 That's the full chain: camera → OpenCV → OSC → TouchDesigner. Worth a 10-second screen recording for your logbook. Run `/logbook 6` on Friday and it'll help you write it up.

---

## What made this session good

- **Context for free:** `/today` and `CLAUDE.md` meant no long explanations.
- **Concept before code:** he asked *why* before writing anything.
- **Tests as the referee:** `/check` turned "it doesn't work" into one precise sentence.
- **Small commits** at each working state.
- **Debug one thing at a time,** with a simple tool (the OSC monitor) before the complex one.
- **Matthew wrote every line of the exercise.**
