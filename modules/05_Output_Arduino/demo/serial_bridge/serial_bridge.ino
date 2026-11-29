/*
  serial_bridge - the 05_Output_Arduino demo.

  Lets Python or TouchDesigner control an LED and a servo, and sends two sensors back.
  It speaks the bootcamp serial protocol: one message per line, KEY,VALUE

    computer -> Arduino     L,0..255    LED brightness
                            S,0..180    servo angle
    Arduino  -> computer    P,0..1023   potentiometer
                            D,cm        distance sensor (-1 = nothing in range)
                            READY       once, after starting

  Wiring (Arduino Uno, or a compatible board):
    LED       pin 5 -> 220 ohm resistor -> LED long leg (+); LED short leg -> GND
    Servo     signal (orange or yellow) -> pin 9, red -> 5V, brown or black -> GND
    Pot       middle leg -> A0, the outer legs -> 5V and GND
    HC-SR04   VCC -> 5V, GND -> GND, TRIG -> pin 7, ECHO -> pin 8
  Nothing connected yet? It still runs: unconnected inputs just give noise or -1.

  Why pin 5 for the LED? The Servo library borrows the timer behind pins 9 and 10,
  so analogWrite() (dimming) stops working on those pins while a servo is attached.

  Try it with:  uv run python modules/05_Output_Arduino/demo/send_from_python.py
  (close the Arduino IDE's Serial Monitor first: only one program can use the port).
*/

#include <Servo.h>

// ---- pins --------------------------------------------------------------
const int LED_PIN = 5;
const int SERVO_PIN = 9;
const int POT_PIN = A0;
const int TRIG_PIN = 7;
const int ECHO_PIN = 8;

// ---- settings ------------------------------------------------------------
const long BAUD_RATE = 115200;                // must match Python / TouchDesigner
const unsigned long SEND_INTERVAL_MS = 50;    // send sensors 20 times per second
const bool USE_DISTANCE_SENSOR = true;        // false if you have no HC-SR04

Servo servo;
unsigned long lastSend = 0;

// ---- receiving lines from the computer ---------------------------------------
const byte LINE_MAX = 32;
char line[LINE_MAX];
byte lineLength = 0;

void handleMessage(char key, int value) {
  switch (key) {
    case 'L':
      analogWrite(LED_PIN, constrain(value, 0, 255));
      break;
    case 'S':
      servo.write(constrain(value, 0, 180));
      break;
    default:
      break;  // unknown keys are ignored, so new senders can't crash old sketches
  }
}

void handleLine(const char* text) {
  // Expect a letter, a comma, then a number: "L,128"
  if (text[0] == '\0' || text[1] != ',') {
    return;
  }
  handleMessage(text[0], atoi(text + 2));
}

void readSerial() {
  // Characters arrive one by one; collect them until a newline ends the message.
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\r') {
      continue;
    }
    if (c == '\n') {
      line[lineLength] = '\0';
      handleLine(line);
      lineLength = 0;
    } else if (lineLength < LINE_MAX - 1) {
      line[lineLength++] = c;
    } else {
      lineLength = 0;  // too long to be ours: throw it away
    }
  }
}

// ---- sensors -----------------------------------------------------------------
long readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);  // a 10 microsecond pulse asks for one measurement
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long echo = pulseIn(ECHO_PIN, HIGH, 25000UL);  // give up after 25 ms (about 4 m)
  if (echo == 0) {
    return -1;
  }
  return (long)(echo / 58UL);  // sound takes about 58 microseconds per cm, there and back
}

void sendValue(char key, long value) {
  Serial.print(key);
  Serial.print(',');
  Serial.print(value);
  Serial.print('\n');  // just '\n': println() adds '\r' too, which shows as blank rows in TouchDesigner
}

// ---- setup and loop ------------------------------------------------------------
void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  servo.attach(SERVO_PIN);
  servo.write(90);
  Serial.begin(BAUD_RATE);
  Serial.print("READY\n");
}

void loop() {
  readSerial();  // never wait for messages; just handle whatever has arrived

  unsigned long now = millis();
  if (now - lastSend >= SEND_INTERVAL_MS) {  // a timer without delay()
    lastSend = now;
    sendValue('P', analogRead(POT_PIN));
    if (USE_DISTANCE_SENSOR) {
      sendValue('D', readDistanceCm());
    }
  }
}
