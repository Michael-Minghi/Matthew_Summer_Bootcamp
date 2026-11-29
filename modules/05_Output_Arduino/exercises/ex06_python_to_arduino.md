# Exercise 6: Python → Arduino, your hand moves a servo

**Goal:** close the loop camera → Python → Arduino *without* TouchDesigner, by combining modules 01, 03 and 05 in one script of your own.
**Time:** 2–3 hours. **Before:** the [`serial_bridge`](../demo/README.md) sketch uploaded and tested, and [03_Input_OpenCV exercise 5](../../03_Input_OpenCV/exercises/ex05_hand_pinch.py) done.

Sometimes you don't need TouchDesigner in the middle. For a single sensor → motor behaviour, one Python script is simpler and easier to start automatically. Knowing both lets you choose.

## Build it

1. Copy [`modules/03_Input_OpenCV/template/camera_loop_template.py`](../../03_Input_OpenCV/template/camera_loop_template.py) to `modules/05_Output_Arduino/exercises/ex06_hand_to_servo.py`.
2. Open the Arduino connection *once*, before the loop. Look at how [`../demo/send_from_python.py`](../demo/send_from_python.py) does it:

   ```python
   from bootcamp.serial_link import ArduinoLink

   with ArduinoLink() as arduino:      # finds the port, waits for READY
       ...                             # your camera loop goes in here
   ```

3. In the loop, track the hand with `HandTracker` (see [`modules/03_Input_OpenCV/demo/hands_to_osc.py`](../../03_Input_OpenCV/demo/hands_to_osc.py)) and turn the index fingertip's x (0..1) into an angle:
   - use `map_range` from `bootcamp.mapping` to go from 0..1 to 0..180;
   - smooth it with `Smoother` so the servo doesn't twitch;
   - send it: `arduino.send("S", angle)`.
4. **Don't flood the board.** The camera runs at about 30 frames per second, and the servo doesn't need more. Only send when the angle has changed by at least 1 degree.
5. **Your pinch switch** (`update_switch` from 03 exercise 5) turns the LED fully on or off: `arduino.send("L", 255)` or `arduino.send("L", 0)`.
6. **Read the distance sensor back:** print or draw the latest `D` value on the camera image (`put_label`). [`../demo/send_from_python.py`](../demo/send_from_python.py) shows how to read messages.

## Think about it

- What should happen to the servo when the hand leaves the picture? Stay where it is, go home, or start an idle sweep? Choose, implement it, and explain why in your logbook.
- What happens if you unplug the USB cable while it runs? Make the script stop with a clear message rather than a long traceback.

**Done when:** the servo follows your hand smoothly, the pinch toggles the LED, the distance is shown on screen, and your script is committed with a short docstring explaining how to run it.
