/*
  Exercise 4 - Move a servo: the first step towards kinetic architecture

  Wiring: servo signal (orange or yellow) -> pin 9, red -> 5V, brown or black -> GND.
          potentiometer on A0 (as in exercise 3).
  Power: ONE small SG90 servo can run from the Arduino's 5V while you test. Two or more,
  or bigger servos, need their own 5 V supply - connect that supply's GND to the Arduino's
  GND. (Your power budget from 01_Python exercise 4 tells you how big.)

  Steps:
    1. Upload: the servo sweeps 0 -> 180 -> 0 degrees.
    2. TODO 1: make the knob set the angle instead (map 0..1023 -> 0..180).
    3. TODO 2: easing. Instead of jumping straight to the knob's angle, move at most
       2 degrees per loop towards it (keep a `current` angle). It suddenly feels alive.
    4. TODO 3: an "idle" behaviour: if the knob hasn't moved for 5 seconds, sweep slowly
       on your own like a louvre breathing; any knob movement takes control back.
  Done when: the servo eases to the knob's position and idles by itself.
*/

#include <Servo.h>

const int SERVO_PIN = 9;
const int POT_PIN = A0;

Servo servo;
int current = 90;   // the angle the servo is at now (for TODO 2)

void setup() {
  servo.attach(SERVO_PIN);
  servo.write(current);
}

void loop() {
  for (int angle = 0; angle <= 180; angle++) {
    servo.write(angle);
    delay(10);
  }
  for (int angle = 180; angle >= 0; angle--) {
    servo.write(angle);
    delay(10);
  }
  // TODO 1-3: replace the sweep above.
  //   int target = map(analogRead(POT_PIN), 0, 1023, 0, 180);
  //   if (current < target) current += min(2, target - current); ...
}
