# Demos: presence and hands → OSC

Two complete scripts. Run them, read them, then take them apart in the exercises.

## `presence_to_osc.py`: is someone there, and where?

```powershell
uv run python modules/03_Input_OpenCV/demo/presence_to_osc.py
uv run python modules/03_Input_OpenCV/demo/presence_to_osc.py --test-pattern --dry-run   # no camera, no TouchDesigner
```

**How it works: background subtraction.** For the first couple of seconds OpenCV learns what the *empty* room looks like (step out of view!). After that, pixels that differ from that memory are "foreground", usually a person. The script cleans up that black-and-white mask, finds the biggest shape and sends its centre. Press `b` to re-learn the room.

| Sends | Range | Meaning |
|---|---|---|
| `/presence_amount` | 0..1 | how much of the picture is "someone" |
| `/presence_found` | 0 or 1 | is there a person-sized shape? |
| `/presence_x`, `/presence_y` | 0..1 | centre of the biggest shape (y up) |

Things to try: stand still for a minute. What happens, and why? (The background slowly "learns" you.) Wave a hand vs. walk across the room. Turn the lights off and on.

## `hands_to_osc.py`: your hand as a controller

```powershell
uv run python modules/03_Input_OpenCV/demo/hands_to_osc.py
uv run python modules/03_Input_OpenCV/demo/hands_to_osc.py --dry-run
```

The first run downloads MediaPipe's hand model (about 8 MB) into `models/`. If the download fails, the error message tells you where to save the file by hand.

| Sends | Range | Meaning |
|---|---|---|
| `/hand_present` | 0 or 1 | is a hand in view? |
| `/hand_x`, `/hand_y` | 0..1 | index fingertip (y up) |
| `/hand_pinch` | 0..1 | 0 = thumb and index apart, 1 = touching |

**Why the pinch is divided by the palm size:** your hand looks bigger near the camera. Dividing the thumb–index gap by the wrist–knuckle distance gives the same number whether you're 50 cm or 3 m away.

## Watching the messages

Open a second terminal (VS Code: the **split terminal** button) and run:

```powershell
uv run python tools/osc_monitor.py
```

Only one program can listen on port 7000. Stop the monitor (`Ctrl+C`) before TouchDesigner's OSC In CHOP needs the port.

## Tests

`tests/test_vision_demos.py` checks the parts that don't need a camera: `find_presence()` on drawn masks, background subtraction on the test pattern, the pinch maths on a made-up hand. Run `uv run pytest`.
