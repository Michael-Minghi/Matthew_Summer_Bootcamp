# Exercise 3: OSC from Python, your camera drives TouchDesigner

**Goal:** connect *your own* vision code (module 03) to TouchDesigner, and understand every link in the chain.
**Time:** 3 hours. **Before:** [demo](../demo/README.md) Parts A–C done, and [03_Input_OpenCV exercise 4](../../03_Input_OpenCV/exercises/ex04_send_osc.py) passing its tests. Planning it first? See [02_Claude exercise 3](../../02_Claude/exercises/ex03_plan_mode.md).

1. **Test the chain without TouchDesigner first.** In one terminal run `uv run python tools/osc_monitor.py`. In a second, run your prop tracker:

   ```powershell
   uv run python modules/03_Input_OpenCV/exercises/ex04_send_osc.py
   ```

   You should see `/activity`, `/prop_found`, `/prop_x` and `/prop_y` arriving. (No green object to hand? Add `--test-pattern`.) Then stop the monitor (`Ctrl+C`), because TouchDesigner needs the port.
2. Open your `bootcamp_demo.toe` (or a copy saved as `exercises/ex03_osc_from_python.toe`). `osc_in` now also shows the `prop_*` channels and `activity`.
3. **A second shape follows your prop** (a green object, for example). Make a `select_prop` → `lag_prop` → `math_prop` → `null_prop` chain, like `select_hand` in Part B, and a second Circle TOP (or a Rectangle TOP) that follows it.
4. **It appears and disappears smoothly.** Use `prop_found` (0 or 1) through a Lag CHOP of about `0.3` `0.5`, and use it as the shape's opacity (Level TOP **Opacity**). No more popping in and out.
5. **Motion makes the room busier.** Map `activity` to something: the noise's speed, a colour, the background brightness.
6. **Stretch: talk back.** Add an **OSC Out CHOP** that sends one channel (for example the current scene number) to `127.0.0.1`, port **7001**. Watch it arrive with:

   ```powershell
   uv run python tools/osc_monitor.py --port 7001
   ```

   Now Python could react to what TouchDesigner decides.

**Reflect (logbook):** draw the chain from webcam to pixels as boxes and arrows (paper photo or Mermaid), including the port numbers. Where did it break the first time, and how did you find out?

**Done when:** your prop moves a shape that fades in and out, `activity` visibly changes the scene, and a short screen recording is in your logbook.
