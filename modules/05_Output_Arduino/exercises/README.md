# 05 · Output: exercises

Each sketch is in its own folder (an Arduino rule: the folder and the `.ino` share a name). Open the `.ino` in the Arduino IDE. The comment at the top has the wiring, the steps (`TODO 1`, `TODO 2`…) and a "done when".

| # | Exercise | You'll learn | Parts | Task |
|---|---|---|---|---|
| 1 | [`ex01_blink_morse`](ex01_blink_morse/ex01_blink_morse.ino) | `setup`/`loop`, functions, arrays, the Serial Monitor | none (on-board LED) | A1 |
| 2 | [`ex02_fade`](ex02_fade/ex02_fade.ino) | PWM, `millis()` instead of `delay()`, perception | LED + resistor | A2 |
| 3 | [`ex03_potentiometer`](ex03_potentiometer/ex03_potentiometer.ino) | analog input, smoothing, the Serial Plotter | pot, LED | A3 |
| 4 | [`ex04_servo`](ex04_servo/ex04_servo.ino) | servos, easing, idle behaviours | servo, pot | A4 (A9) |
| 5 | [`ex05_distance_sensor`](ex05_distance_sensor/ex05_distance_sensor.ino) | ultrasonic sensing, hysteresis, the protocol | HC-SR04, LED | A5 |
| 6 | [Python → Arduino](ex06_python_to_arduino.md) | camera → Python → servo, no TouchDesigner | servo | A6 |
| 7 | [`ex07_led_strip`](ex07_led_strip/ex07_led_strip.ino) (stretch) | addressable LEDs, external power | WS2812B strip, 5 V supply | A7 |

No hardware with you? Most of these run in the [Wokwi](https://wokwi.com/) simulator: start a new Arduino Uno project there, paste the sketch, and add the parts.

**Stuck?** `/hint ex04_servo` works for sketches too. Tell Claude your wiring pin by pin, and what you see.
