# Demo: `serial_bridge`, the Arduino side of the chain

`serial_bridge.ino` turns the Arduino into a small, reliable "device" that anything on your laptop can control: Python, TouchDesigner, or you, typing in the Serial Monitor.

| Receives | Does | Sends back (20 times per second) |
|---|---|---|
| `L,0..255` | LED brightness on pin 5 | `P,0..1023`: the knob on A0 |
| `S,0..180` | servo angle on pin 9 | `D,<cm>`: the distance sensor (`-1` = nothing) |

## 1. Wire it

You can start with **nothing** connected (only the readings will be noise), and add parts one by one.

| Part | Connections |
|---|---|
| LED | pin **5** → 220 Ω resistor → LED long leg (+); LED short leg (−) → **GND** |
| Servo (SG90) | orange/yellow (signal) → pin **9**; red → **5V**; brown/black → **GND** |
| Potentiometer | middle leg → **A0**; outer legs → **5V** and **GND** |
| HC-SR04 | VCC → **5V**, GND → **GND**, TRIG → pin **7**, ECHO → pin **8** |

No distance sensor? Set `USE_DISTANCE_SENSOR` to `false` at the top of the sketch.

## 2. Upload it

1. Open `modules/05_Output_Arduino/demo/serial_bridge/serial_bridge.ino` in the Arduino IDE (*File → Open*). The folder and the file share a name, as Arduino requires.
2. Choose the board (*Arduino Uno*) and its port at the top.
3. Click **Upload** (the → arrow). Wait for "Done uploading".

## 3. Test it by hand: the Serial Monitor

1. Open the **Serial Monitor** (magnifier icon, top right). Set the speed to **115200 baud**, and the line ending to **New Line** (or *Both NL & CR*; the sketch ignores the extra `\r`).
2. You'll see `READY`, then a stream of `P,…` and `D,…` lines. Turn the knob and wave your hand.
3. Type `L,255` and press Enter: the LED turns fully on. `L,20`: dim. `S,0`, `S,90`, `S,180`: the servo moves.
4. **Close the Serial Monitor** before the next step. Only one program can use the port.

## 4. Test it from Python

```powershell
uv run python modules/05_Output_Arduino/demo/send_from_python.py                    # LED breathes
uv run python modules/05_Output_Arduino/demo/send_from_python.py --key S --high 180  # servo sweeps
uv run python modules/05_Output_Arduino/demo/send_from_python.py --port COM4         # if it can't find the board
```

It finds the board by itself (`tools/list_serial_ports.py` shows what it sees), waits for `READY`, sends a slow wave and prints the sensor values coming back. Read it: it's short, and it uses `ArduinoLink` from [`src/bootcamp/serial_link.py`](../../../src/bootcamp/serial_link.py).

## 5. Then TouchDesigner

[TouchDesigner demo, Parts D and E](../../04_Interaction_TouchDesigner/demo/README.md#part-d-numbers-out-touchdesigner--arduino) connects this sketch to your hand tracking.

## How the sketch works (read it alongside)

- **No `delay()` in `loop()`.** It checks the clock with `millis()` and sends sensor values every 50 ms, so it never misses an incoming message.
- **Reading lines:** characters arrive one at a time. `readSerial()` collects them into `line` until a `'\n'` arrives, then `handleLine()` splits `L,128` into the key `L` and the value 128.
- **Unknown keys are ignored**, and values are `constrain`ed to a safe range. A typo can't make the servo try to reach 500°.
- **`Serial.print('\n')`, not `println()`.** `println` adds `\r\n`, and the extra `\r` shows up as empty rows in TouchDesigner.
