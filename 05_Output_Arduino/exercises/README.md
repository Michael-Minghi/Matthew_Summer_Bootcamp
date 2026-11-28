# 05 · Output: exercises

Each sketch is in its own folder (an Arduino rule: the folder and the `.ino` share a name). Open the `.ino` in the Arduino IDE. The comment at the top has the wiring, the steps (`TODO 1`, `TODO 2`…) and a "done when".

| # | Exercise | You'll learn | Parts | Week |
|---|---|---|---|---|
| 1 | [`ex01_blink_morse`](ex01_blink_morse/ex01_blink_morse.ino) | `setup`/`loop`, functions, arrays, the Serial Monitor | none (on-board LED) | 5 (or the holidays) |
| 2 | [`ex02_fade`](ex02_fade/ex02_fade.ino) | PWM, `millis()` instead of `delay()`, perception | LED + resistor | 5 |
| 3 | [`ex03_potentiometer`](ex03_potentiometer/ex03_potentiometer.ino) | analog input, smoothing, the Serial Plotter | pot, LED | 5 |
| 4 | [`ex04_servo`](ex04_servo/ex04_servo.ino) | servos, easing, idle behaviours | servo, pot | 5 |
| 5 | [`ex05_distance_sensor`](ex05_distance_sensor/ex05_distance_sensor.ino) | ultrasonic sensing, hysteresis, the protocol | HC-SR04, LED | 5 |
| 6 | [Python → Arduino](ex06_python_to_arduino.md) | camera → Python → servo, no TouchDesigner | servo | 6 |
| 7 | [`ex07_led_strip`](ex07_led_strip/ex07_led_strip.ino) (stretch) | addressable LEDs, external power | WS2812B strip, 5 V supply | 6–8 |

No hardware with you? Most of these run in the [Wokwi](https://wokwi.com/) simulator: start a new Arduino Uno project there, paste the sketch, and add the parts.

**Stuck?** `/hint ex04_servo` works for sketches too. Tell Claude your wiring pin by pin, and what you see.
