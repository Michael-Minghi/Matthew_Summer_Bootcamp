# Demo: build `bootcamp_demo.toe`, step by step

A TouchDesigner project file is binary, so this demo is a **build guide**: you make the project yourself, one checked step at a time. It's the backbone of the whole bootcamp: **hand → TouchDesigner → visuals and Arduino → sensors back into TouchDesigner**.

| Part | What | When | Needs |
|---|---|---|---|
| [A](#part-a-numbers-in-osc-in-chop) | numbers in over OSC | week 6 (T5) | `tools/osc_test_sender.py` |
| [B](#part-b-clean-the-signal-select--lag--math--null) | tidy and smooth them | week 6 (T5) | |
| [C](#part-c-visuals-that-follow-the-numbers) | visuals driven by the numbers | week 6 (T5) | (a webcam, at the end) |
| [D](#part-d-numbers-out-touchdesigner--arduino) | TouchDesigner → Arduino (LED, servo) | week 8 (T8) | Arduino with `serial_bridge` |
| [E](#part-e-numbers-in-from-the-arduino) | Arduino sensors → TouchDesigner | week 8 (T8) | pot and/or distance sensor |

The finished network (solid arrows are wires; dotted arrows are references inside parameter expressions):

```mermaid
flowchart LR
  py["Python<br/>osc_test_sender.py<br/>or hands_to_osc.py"] -- "OSC :7000" --> osc_in["osc_in<br/>OSC In CHOP"]
  osc_in --> select_hand --> lag_hand --> null_hand
  null_hand --> select_pos --> math_pos --> null_pos
  osc_in --> select_presence --> lag_presence --> null_presence
  null_pos -.-> circle1["circle1<br/>Circle TOP"]
  null_hand -.-> circle1
  null_presence -.-> bg["bg<br/>Constant TOP"]
  circle1 --> over1["over1<br/>Over TOP"]
  bg --> over1
  over1 --> out_visual
  null_hand --> select_to_arduino --> rename_to_arduino --> null_to_arduino
  null_to_arduino -.-> chopexec1["chopexec1<br/>CHOP Execute DAT"]
  chopexec1 -.-> serial1["serial1<br/>Serial DAT"]
  serial1 -- "L,128  S,90" --> ard["Arduino<br/>serial_bridge.ino"]
  ard -- "P,512  D,87" --> serial1
  serial1 -.-> cb["serial1_callbacks"] -.-> sensor_values["sensor_values<br/>Constant CHOP"]
```

> [!TIP]
> After each part: **save (`Ctrl+S`) and commit** with a message saying what now works. If a later step breaks something, you can always get back.

## Part 0: Set up the project file (10 min)

1. Start TouchDesigner. **File → New**. (If the new project contains example operators, select them and press `Delete`.)
2. **File → Save As…** → in your repo, open `modules/04_Interaction_TouchDesigner/demo/` → name it `bootcamp_demo.toe`. The scripts this demo uses are already next to it, in `scripts/`.
3. **Edit → Preferences**: turn off **Increment Filename on Save** and **Create Link Filename on Save**. Now every save overwrites `bootcamp_demo.toe` instead of making `bootcamp_demo.1.toe`, `.2.toe`… which Git would see as new files.

To add an operator: press `Tab` in the network, pick the family tab (CHOP, TOP, DAT…), then the operator, and click to place it. To **rename** one, click its name and type. The names below matter, because expressions and scripts refer to them.

## Part A: Numbers in (OSC In CHOP)

1. In a VS Code terminal, start the fake sensor data and leave it running:

   ```powershell
   uv run python tools/osc_test_sender.py
   ```

2. In TouchDesigner, add an **OSC In CHOP** and name it `osc_in`. Set **Network Port** to `7000`.
3. Windows may ask whether TouchDesigner may use the network. Allow it (private networks).
4. **Check:** zoom in on `osc_in`. Its viewer shows seven moving channels: `hand_pinch`, `hand_present`, `hand_x`, `hand_y`, `presence_amount`, `presence_x`, `presence_y`. The OSC address `/hand_x` became the channel `hand_x`.

Nothing there? Is the test sender still running? Is `tools/osc_monitor.py` running? It would be holding port 7000, and only one program can listen on a port. Is the port exactly `7000`?

## Part B: Clean the signal (Select → Lag → Math → Null)

Camera data is jumpy and arrives all mixed together. Treat it like a signal: pick what you need, smooth it, rescale it, then give it a stable name.

1. **Select CHOP** `select_hand`. Wire `osc_in` into it: drag from the small output connector on the right of `osc_in` to the input on the left of `select_hand`. Set **Channel Names** to `hand_*`. You should see four channels.
2. **Lag CHOP** `lag_hand`. Set **Lag** to `0.1` and `0.3` (seconds: how fast it follows when the value rises, and when it falls). Quick to respond, slow to let go: it feels calm.
3. **Null CHOP** `null_hand`. This is the chain's "socket": everything else will point at `null_hand`, so you can change what comes before it without breaking anything.
4. Positions for the picture: **Select CHOP** `select_pos` (input: `null_hand`, Channel Names `hand_x hand_y`) → **Math CHOP** `math_pos` → **Null CHOP** `null_pos`. On the Math CHOP's **Range** page set **From Range** `0` `1` and **To Range** `-0.5` `0.5`.
   *Why:* our OSC values run 0..1, but the Circle TOP measures from the **centre** of the image: −0.5 is the left (or bottom) edge, +0.5 the right (or top).
5. The same for presence: **Select** `select_presence` (input: `osc_in`, Channel Names `presence_*`) → **Lag** `lag_presence` (Lag `0.5` `1`) → **Null** `null_presence`.

**Check:** `null_pos` shows two smooth channels moving between −0.5 and 0.5. Compare them with the raw `osc_in`.

## Part C: Visuals that follow the numbers

1. **Circle TOP** `circle1`.
   - **Common** page: **Output Resolution** → *Custom Resolution*; **Resolution** `1280` `720`.
   - **Circle** page: set the units menu next to **Radius** to *Fraction Aspect* (so it stays round) and the one next to **Center** to *Fraction*.
2. **The centre follows the hand.** Hover over **Center** and press the **+** that appears. For the X value, click the **blue** box (expression mode) and type:

   ```python
   op('null_pos')['hand_x']
   ```

   and for Y: `op('null_pos')['hand_y']`. The field turns blue and the value changes live.
   *Shortcut:* you can also drag `null_pos` onto the Center parameter and choose **CHOP Reference**.
3. **The size follows the pinch.** Set both Radius values to the expression `0.15 - 0.1 * op('null_hand')['hand_pinch']`: an open hand gives a big circle, a pinch a small one.
4. **The room follows presence.** **Constant TOP** `bg`, the same resolution (1280 × 720). For its **Color**: Red `0.02`, Green `0.05`, and for Blue the expression `0.05 + 0.4 * op('null_presence')['presence_amount']`.
5. **Over TOP** `over1`: wire `circle1` into its **first** input and `bg` into its **second**. The Over TOP puts input 1 over input 2. If you only see black around the circle, make `circle1`'s background transparent: set the alpha of its **Background Color** to 0.
6. **Null TOP** `out_visual` after `over1`. To see it big, right-click it → **View…**.
7. **Check:** the circle drifts around and shrinks with the fake pinch, and the background slowly breathes.
8. **Now with your real hand.** Stop the test sender (`Ctrl+C`) and run:

   ```powershell
   uv run python modules/03_Input_OpenCV/demo/hands_to_osc.py
   ```

   Move your hand. Then try `presence_to_osc.py` instead. Run one camera script at a time: only one program can use the webcam.
9. Save, then commit `bootcamp_demo.toe`: *"Demo parts A-C: my hand moves the circle"*.

> [!NOTE]
> An expression is Python. `op('null_pos')` finds the operator called `null_pos` **in the same network**, and `['hand_x']` picks its channel. If the field turns red, hover over it to read the error. Usually it's a typo in the name.

## Part D: Numbers out (TouchDesigner → Arduino)

**First:** upload and test `serial_bridge` as in [`modules/05_Output_Arduino/demo/README.md`](../../05_Output_Arduino/demo/README.md). Then **close the Arduino IDE's Serial Monitor** and stop `send_from_python.py`. Only one program can use the port.

1. Find the port: `uv run python tools/list_serial_ports.py` (for example `COM4`).
2. **Serial DAT** `serial1` (it gets this name by default). Set **Port** to your port, **Baud Rate** `115200`, **Row/Callback Format** *One Per Line*, **Maximum Lines** `20` (so the table doesn't grow forever), then **Active** On.
   **Check:** after a second or two (the board restarts when the port opens) you see `READY`, then rows like `P,512` and `D,87`.
3. What to send: **Select CHOP** `select_to_arduino` (input: `null_hand`, Channel Names `hand_pinch hand_x`) → **Rename CHOP** `rename_to_arduino` (**From** `hand_pinch hand_x`, **To** `led servo`) → **Null CHOP** `null_to_arduino`. It now has two channels, `led` and `servo`, both 0..1.
4. **CHOP Execute DAT** `chopexec1`: set **CHOP** to `null_to_arduino`, **Value Change** On, and Off to On / While On / On to Off / While Off all Off. On its **File** page: **File** `scripts/serial_out_chopexec.py`, **Sync to File** On. The DAT now shows the script from this repo.
5. **Check:** pinch, and the LED gets brighter. Move your hand left and right, and the servo turns. Open [`scripts/serial_out_chopexec.py`](scripts/serial_out_chopexec.py) in VS Code and read how: it turns 0..1 into `L,0..255` and `S,0..180`.
6. Save and commit.

> [!WARNING]
> Before you upload a new sketch from the Arduino IDE, switch `serial1`'s **Active** Off. Otherwise the upload fails with a "port busy" or "access denied" error.

## Part E: Numbers in from the Arduino

1. **Constant CHOP** `sensor_values` with two channels: the first named `distance`, the second `pot` (values 0).
2. When you created `serial1`, TouchDesigner made a small DAT docked to it called `serial1_callbacks`. It's what the Serial DAT's **Callbacks DAT** parameter points to. (If it's missing, add a Text DAT and point **Callbacks DAT** at it.) On its **File** page: **File** `scripts/serial_in_callbacks.py`, **Sync to File** On.
3. **Check:** turn the knob and `sensor_values`' `pot` channel changes (0..1023); move your hand in front of the distance sensor and `distance` follows (in cm). [`scripts/serial_in_callbacks.py`](scripts/serial_in_callbacks.py) does this, one message at a time. Read it: it's short.
4. **Use it:** **Select** `select_distance` (from `sensor_values`, Channel Names `distance`) → **Math** `math_near` (From Range `150` `20`, To Range `0` `1`: far = 0, near = 1) → **Limit CHOP** `limit_near` (Type *Clamp*, Minimum `0`, Maximum `1`) → **Lag** `lag_near` → **Null** `null_near`. The channel is still called `distance`, but now 1 means *very close*.
5. Make the room react to someone close to the sensor. Change `bg`'s blue expression to `0.05 + 0.4 * op('null_near')['distance']`.
6. **Your turn:** make the knob change the circle's colour.
7. Save and commit: *"Demo parts D-E: TouchDesigner and the Arduino talk both ways"*. 🎉 That's the complete chain.

## When something doesn't work

| Symptom | Most likely | Try |
|---|---|---|
| `osc_in` shows no channels | sender not running; another program on port 7000; firewall | stop `osc_monitor.py`; check the port; allow TouchDesigner in Windows Firewall |
| expression field red | operator name typo, or the operator is in a different network | hover to read the error; compare names letter by letter |
| `serial1` stays empty | wrong port; Active off; another program has the port | `tools/list_serial_ports.py`; close the Serial Monitor; Active off → on |
| strange characters in `serial1` | baud rates don't match | 115200 in the sketch *and* the Serial DAT |
| LED/servo don't react | wrong CHOP in `chopexec1`; Value Change off; channels not named `led`/`servo` | check `null_to_arduino`'s channel names |
| `bootcamp_demo.1.toe` appears | Increment Filename on Save is on | Part 0, step 3, then delete the extra file |
| all of it is slow | a big viewer or many viewers open | close viewers; check the frame rate in the top bar (aim for 60) |

Still stuck? Describe your network and what you see to Claude (`/hint` works here too), or take a screenshot.
