/*
  Exercise 2 - Fade and "breathe" an LED (PWM)

  Wiring: pin 5 -> 220 ohm resistor -> LED long leg (+); LED short leg (-) -> GND.
  (Always use a resistor with an LED: without one it draws too much current and dies.)

  analogWrite(pin, 0..255) switches the pin on and off very fast ("PWM"); the LED
  looks dimmer the shorter the "on" part is. Only pins marked ~ can do this.

  Steps:
    1. Upload: the LED fades up and down with two for-loops.
    2. TODO 1: make it fade twice as fast.
    3. TODO 2: replace both loops with a "breathing" light that uses millis() and sin()
       instead of delay():
           float t = millis() / 1000.0;                              // seconds since start
           float wave = (sin(2 * PI * t / PERIOD_S) + 1) / 2;        // 0..1, smooth
           analogWrite(LED_PIN, (int)(wave * 255));
    4. TODO 3: a straight fade looks "mostly bright" because eyes aren't linear.
       Try squaring the wave (wave * wave) before scaling to 255. Better?
  Done when: you have a calm breathing light, and you can explain in your logbook why
  delay() makes it impossible to also read a sensor at the same time.
*/

const int LED_PIN = 5;
const int STEP_DELAY_MS = 8;   // TODO 1
const float PERIOD_S = 4.0;    // one breath, in seconds (used in TODO 2)

void setup() {
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  for (int brightness = 0; brightness <= 255; brightness++) {
    analogWrite(LED_PIN, brightness);
    delay(STEP_DELAY_MS);
  }
  for (int brightness = 255; brightness >= 0; brightness--) {
    analogWrite(LED_PIN, brightness);
    delay(STEP_DELAY_MS);
  }
  // TODO 2: delete the two loops above and write the breathing version here.
}
