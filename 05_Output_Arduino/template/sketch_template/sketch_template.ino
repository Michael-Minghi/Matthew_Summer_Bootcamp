/*
  sketch_template - copy this folder to start a new sketch.

  Arduino rule: the folder and the .ino file must have the SAME name
  (my_louvre/my_louvre.ino). Rename both when you copy.

  The shape of a good interactive sketch:
    1. pins and settings at the top, in one place
    2. small helper functions with clear names
    3. setup() runs once; loop() runs forever and NEVER waits long
       (use millis() timers instead of delay(), so messages are never missed)

  Wiring:  (write it here - future you will thank you)
*/

// 1. Pins and settings ------------------------------------------------------
const int LED_PIN = 5;
const long BAUD_RATE = 115200;
const unsigned long UPDATE_INTERVAL_MS = 50;

unsigned long lastUpdate = 0;

// 2. Receiving bootcamp protocol lines ("KEY,VALUE\n") -----------------------
const byte LINE_MAX = 32;
char line[LINE_MAX];
byte lineLength = 0;

void handleMessage(char key, int value) {
  // TODO: react to your keys
  if (key == 'L') {
    analogWrite(LED_PIN, constrain(value, 0, 255));
  }
}

void readSerial() {
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\r') {
      continue;
    }
    if (c == '\n') {
      line[lineLength] = '\0';
      if (lineLength >= 3 && line[1] == ',') {
        handleMessage(line[0], atoi(line + 2));
      }
      lineLength = 0;
    } else if (lineLength < LINE_MAX - 1) {
      line[lineLength++] = c;
    } else {
      lineLength = 0;
    }
  }
}

void sendValue(char key, long value) {
  Serial.print(key);
  Serial.print(',');
  Serial.print(value);
  Serial.print('\n');
}

// 3. setup() and loop() ---------------------------------------------------------
void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(BAUD_RATE);
  Serial.print("READY\n");
}

void loop() {
  readSerial();

  unsigned long now = millis();
  if (now - lastUpdate >= UPDATE_INTERVAL_MS) {
    lastUpdate = now;
    // TODO: read sensors / update animations here, e.g.
    // sendValue('P', analogRead(A0));
  }
}
