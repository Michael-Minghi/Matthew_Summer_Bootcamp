/*
  Exercise 3 - Read a knob and watch it in the Serial Plotter

  Wiring: potentiometer middle leg -> A0, outer legs -> 5V and GND.
          LED on pin 5 with a 220 ohm resistor (as in exercise 2).

  analogRead() measures a voltage between 0 V and 5 V and gives a number 0..1023.
  The Serial Plotter (Tools > Serial Plotter, 115200 baud) draws every number you print.

  Steps:
    1. Upload, open the Serial Plotter, turn the knob. Watch the line.
    2. TODO 1: make the LED follow the knob: map(raw, 0, 1023, 0, 255).
    3. TODO 2: smooth the reading with the average of the last 10 values (use the array
       below), and plot both:   raw:512 smooth:498   (the plotter uses the names as labels)
    4. TODO 3: wiggle the knob fast. What does smoothing cost you? (Hint: lag.)
  Done when: the plotter shows two labelled lines and the LED follows the knob.
*/

const int POT_PIN = A0;
const int LED_PIN = 5;

const int WINDOW = 10;
int history[WINDOW];   // the last 10 readings (for TODO 2)
int nextIndex = 0;

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  for (int i = 0; i < WINDOW; i++) {
    history[i] = 0;
  }
}

void loop() {
  int raw = analogRead(POT_PIN);

  // TODO 1: analogWrite(LED_PIN, ...);

  // TODO 2: store raw in history[nextIndex], move nextIndex on (wrap around with % WINDOW),
  //         add up the array and divide by WINDOW to get `smooth`.

  Serial.print("raw:");
  Serial.println(raw);
  delay(20);
}
