/*
  Exercise 5 - Sense a visitor with an ultrasonic sensor (HC-SR04)

  Wiring: VCC -> 5V, GND -> GND, TRIG -> pin 7, ECHO -> pin 8.
          LED on pin 5 with a 220 ohm resistor (as in exercise 2).

  The sensor clicks out a burst of ultrasound and times the echo. Sound travels about
  343 m/s, so each centimetre (there and back) takes about 58 microseconds.

  Steps:
    1. Upload, open the Serial Monitor (115200), move your hand in front of the sensor.
    2. TODO 1: the closer you are, the brighter the LED: 20 cm -> 255, 150 cm -> 0.
       Use map() and constrain(), and ignore readings of -1 (nothing in range).
    3. TODO 2: presence with hysteresis (as in 03_Input_OpenCV exercise 5): "someone is
       here" switches ON below 80 cm and only OFF again above 100 cm. Print ARRIVED or LEFT
       only at the moment it changes.
    4. TODO 3: speak the bootcamp protocol so Python and TouchDesigner can listen:
       print "D,<cm>" followed by '\n' instead of the plain number (see demo/serial_bridge).
  Done when: the LED reacts smoothly and each visit prints exactly one ARRIVED and one LEFT.
*/

const int TRIG_PIN = 7;
const int ECHO_PIN = 8;
const int LED_PIN = 5;

bool someoneHere = false;  // for TODO 2

long readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long echo = pulseIn(ECHO_PIN, HIGH, 25000UL);  // wait at most 25 ms
  if (echo == 0) {
    return -1;  // no echo: nothing within about 4 m
  }
  return (long)(echo / 58UL);
}

void setup() {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  long cm = readDistanceCm();
  Serial.println(cm);

  // TODO 1: LED brightness from distance
  // TODO 2: presence with hysteresis
  // TODO 3: protocol output

  delay(50);
}
