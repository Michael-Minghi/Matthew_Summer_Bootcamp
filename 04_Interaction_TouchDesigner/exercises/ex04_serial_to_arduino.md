# Exercise 4: Serial to Arduino, a space that moves

**Goal:** TouchDesigner controls hardware, and hardware controls TouchDesigner. Your first piece of responsive architecture.
**Time:** 3–4 hours. **Before:** [demo](../demo/README.md) Parts D–E done, and the [`serial_bridge`](../../05_Output_Arduino/demo/) sketch uploaded.

## Part A: a louvre that opens when someone comes near

1. Mount a strip of card on the servo horn: that's your louvre (or a flap, or a petal).
2. In TouchDesigner, drive the servo from **presence** instead of the hand: `null_presence` → a chain ending in `null_to_arduino` with a channel named `servo`.
3. Mapping matters more than code here:
   - closed (0) when nobody's there, open when someone is;
   - opening should feel gentle: a Lag of `1` to `2` seconds;
   - an old trick: let it *breathe* a little when the room is empty (add a slow LFO with a small range).
4. Film it next to the camera view.

## Part B: closing the loop with the distance sensor

1. The **distance sensor** (`D`) drives your visuals (demo Part E): closer means brighter, bigger or faster. Your choice.
2. Decide what wins when the camera and the distance sensor disagree. Write the rule in your logbook (for example, "the higher value wins", or "the camera only counts when nobody is close").

## Part C (stretch): add the LED strip

1. Build [05_Output_Arduino exercise 7](../../05_Output_Arduino/exercises/ex07_led_strip/ex07_led_strip.ino) (an LED strip that listens to `N,0..100`). Mind the power and safety notes.
2. Extend your copy of `serial_out_chopexec.py`: a channel `strip` (0..1) sends `N,0..100`. One `elif` is enough. (Copy the demo script into `exercises/scripts/` first, so the demo keeps working.)
3. Drive it from the sound level of [exercise 2](ex02_audio_reactive.md): a level meter for the room.

> [!WARNING]
> Servos and LED strips draw more current than USB can safely give. Use a separate 5 V supply and connect its GND to the Arduino's GND. See [05_Output_Arduino](../../05_Output_Arduino/README.md) and your power budget from [01_Python exercise 4](../../01_Python/exercises/ex04_power_budget.py).

**Done when:** the louvre reacts to people with a gentle motion, the distance sensor changes the visuals, and a video of both is in your logbook.
