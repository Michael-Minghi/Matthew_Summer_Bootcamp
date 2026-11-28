# 05 · Output: Arduino, light and motion

> The hands: an Arduino turns numbers into light and motion (LEDs, servos) and reads physical sensors

**Why this matters for your thesis.** Screens and projectors are only half of an interactive space. The other half is *physical*: a louvre that opens, a light that follows you, a surface that moves. An Arduino is a small, cheap computer that switches LEDs, turns motors and reads sensors, and that your laptop (Python or TouchDesigner) can talk to over USB. It's how architects prototype responsive façades, kinetic installations and stage machinery at model scale.

```mermaid
flowchart LR
  td["TouchDesigner or Python"] -- "USB serial: L,128  S,90  N,40" --> ard["Arduino Uno"]
  ard --> led["LEDs / LED strip"]
  ard --> servo["servo motors"]
  pot["knob (pot)"] --> ard
  dist["distance sensor"] --> ard
  ard -- "P,512  D,87" --> td
```

## Software and documentation

| | |
|---|---|
| **Arduino IDE 2**: where you write and upload sketches | [arduino.cc/en/software](https://www.arduino.cc/en/software) |
| **Arduino docs**: language reference, guides, every board | [docs.arduino.cc](https://docs.arduino.cc/) |
| **Built-in examples**: Basics, Digital, Analog, Communication… (also in the IDE: *File → Examples*) | [docs.arduino.cc/built-in-examples](https://docs.arduino.cc/built-in-examples/) |
| **Wokwi**: a free online Arduino *simulator*, to test a sketch and wiring with no hardware | [wokwi.com](https://wokwi.com/) |
| **ITP Physical Computing** (NYU): the classic course for artists and designers | [itp.nyu.edu/physcomp](https://itp.nyu.edu/physcomp/) |
| **Adafruit NeoPixel Überguide**: everything about addressable LED strips | [learn.adafruit.com/adafruit-neopixel-uberguide](https://learn.adafruit.com/adafruit-neopixel-uberguide) |

**First connection:** plug the board in with a USB cable, open the IDE, and choose your board and port from the drop-down at the top (*Arduino Uno*, and a `COM` port). If no port appears:

- Try another cable. Many USB cables are **charge-only** and carry no data.
- Your board may be an Uno-compatible clone with a **CH340** USB chip. Windows usually installs its driver by itself; if not, see SparkFun's [CH340 driver guide](https://learn.sparkfun.com/tutorials/how-to-install-ch340-drivers/all).

## The bootcamp serial protocol

Everything in this repo (Python, TouchDesigner, every sketch) speaks the same tiny language: **one message per line, `KEY,VALUE`**, at **115200 baud**.

| Direction | Message | Meaning |
|---|---|---|
| computer → Arduino | `L,0`…`L,255` | LED brightness |
| | `S,0`…`S,180` | servo angle (degrees) |
| | `N,0`…`N,100` | LED strip: how much is lit (%) |
| Arduino → computer | `P,0`…`P,1023` | potentiometer (knob) |
| | `D,<cm>` | distance sensor; `D,-1` = nothing in range |
| | `READY` | sent once when the sketch starts |

Why so simple? You can type it by hand in the Serial Monitor to test, and read it with your eyes when debugging. A new key never breaks an old sketch: unknown keys are ignored.

## Shopping list

Most starter kits include the first block. Check yours.

| In most kits | Extra, for the later exercises and the capstone |
|---|---|
| Arduino Uno (or a compatible board) + USB cable | **WS2812B ("NeoPixel") LED strip**: 30 or 60 LEDs per metre, 5 V |
| breadboard, jumper wires | **5 V power supply** sized for the strip (60 LEDs ≈ 3.6 A at full white: get 4 A or more) + a DC barrel-jack-to-screw-terminal adapter |
| LEDs and 220 Ω resistors | **1000 µF capacitor** (6.3 V or more) and a **330 Ω resistor** for the strip |
| 10 kΩ potentiometer | 2–4 more **SG90 servos** for a kinetic panel |
| SG90 micro servo | a **USB data cable** you trust |
| HC-SR04 ultrasonic distance sensor | card, foam board, wire and hot glue for models |

## Pitfalls (read once, save hours)

1. **Only one program can use the port.** The Arduino IDE's Serial Monitor, a Python script, TouchDesigner's Serial DAT: one at a time. "Access denied" or "port busy" almost always means another program has it.
2. **The board restarts when a program opens the port.** It takes about 2 seconds, then the sketch prints `READY`. Our Python helper waits for this.
3. **Matching baud rates.** 115200 in the sketch *and* in the Serial Monitor, Python and TouchDesigner. Random symbols mean they don't match.
4. **LEDs always need a resistor** (220 Ω for a single LED on 5 V), or they burn out.
5. **Servos and strips need power.** One small servo can run from the Arduino's 5 V pin while testing. More than that needs a separate 5 V supply, with **its GND connected to the Arduino's GND**. A board that resets randomly, or a servo that jitters, usually means not enough power. Size it with [01_Python exercise 4](../01_Python/exercises/ex04_power_budget.py).
6. **The Servo library steals pins 9 and 10 from `analogWrite`.** While a servo is attached, dimming (PWM) stops working on those two pins on an Uno. That's why our LED is on pin 5.
7. **`delay()` blinds the board.** While it waits, it can't read messages or sensors. Interactive sketches use `millis()` timers ([exercise 2](exercises/ex02_fade/ex02_fade.ino)).
8. **Never connect anything to mains (230 V) power.** Low voltage only.

## In this folder

| Folder | What's inside |
|---|---|
| [`demo/`](demo/) | [`serial_bridge/`](demo/serial_bridge/serial_bridge.ino): the sketch that lets Python and TouchDesigner control an LED and a servo and read two sensors · [`send_from_python.py`](demo/send_from_python.py): test it from Python. Read [`demo/README.md`](demo/README.md). |
| [`template/`](template/) | [`sketch_template/`](template/sketch_template/sketch_template.ino): the shape of a good interactive sketch (pins at the top, `millis()` timers, protocol parsing) |
| [`exercises/`](exercises/) | seven exercises, from blinking your name to an LED-strip level meter |
