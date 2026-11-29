/*
  Exercise 7 (stretch) - An addressable LED strip as a level meter

  Needs: a WS2812B / "NeoPixel" strip, and the "Adafruit NeoPixel" library
  (Arduino IDE: Library Manager on the left, search "Adafruit NeoPixel", Install).

  POWER AND SAFETY - read before wiring (Adafruit NeoPixel Uberguide, "Best Practices"):
    * More than about 8 LEDs: power the strip from its own 5 V supply, NOT the Arduino's
      5V pin. Connect the supply's GND to the Arduino's GND.
    * Put a large capacitor (about 1000 uF, 6.3 V or more) across the strip's + and -,
      and a 300-500 ohm resistor in the data line, close to the strip.
    * Size the supply with 01_Python exercise 4: each LED at full white is about 0.06 A,
      so 60 LEDs is about 3.6 A. Keep BRIGHTNESS low while testing.

  Wiring: Arduino pin 6 -> 330 ohm resistor -> strip DIN
          strip 5V -> supply +5V,  strip GND -> supply GND -> Arduino GND

  Protocol: "N,0..100\n" sets how much of the strip is lit (in percent). TouchDesigner
  can send it from a sound level or from presence (04_Interaction_TouchDesigner ex04).

  Steps:
    1. Install the library, set NUM_PIXELS to your strip, upload: a slow rainbow test.
    2. TODO 1: in handleMessage(), store the value for key 'N' in `level`.
    3. TODO 2: in showLevel(), light the first (level% of NUM_PIXELS) pixels, rest off.
    4. TODO 3: colour by position like a sound meter: green -> amber -> red.
    5. Test from Python:
       uv run python modules/05_Output_Arduino/demo/send_from_python.py --key N --low 0 --high 100
  Done when: the bar rises and falls smoothly with the values you send.
*/

#include <Adafruit_NeoPixel.h>

const int STRIP_PIN = 6;
const int NUM_PIXELS = 30;
const int BRIGHTNESS = 60;   // 0..255 - low = less current and less glare

Adafruit_NeoPixel strip(NUM_PIXELS, STRIP_PIN, NEO_GRB + NEO_KHZ800);
int level = -1;              // -1 = no message yet, so show the test pattern

const byte LINE_MAX = 32;
char line[LINE_MAX];
byte lineLength = 0;

void handleMessage(char key, int value) {
  // TODO 1: if key is 'N', store constrain(value, 0, 100) in level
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

void showTestPattern() {
  unsigned long hue = millis() * 10UL;  // slowly rotating rainbow
  for (int i = 0; i < NUM_PIXELS; i++) {
    unsigned int pixelHue = (unsigned int)(hue + (65536UL * i) / NUM_PIXELS);
    strip.setPixelColor(i, strip.gamma32(strip.ColorHSV(pixelHue)));
  }
  strip.show();
}

void showLevel(int percent) {
  strip.clear();
  // TODO 2: int lit = NUM_PIXELS * percent / 100; then set pixels 0 .. lit-1,
  //         e.g. strip.setPixelColor(i, strip.Color(0, 255, 0));
  // TODO 3: choose the colour from i (green at the bottom, red at the top)
  strip.show();
}

void setup() {
  strip.begin();
  strip.setBrightness(BRIGHTNESS);
  strip.show();  // all off
  Serial.begin(115200);
  Serial.print("READY\n");
}

void loop() {
  readSerial();
  if (level < 0) {
    showTestPattern();
  } else {
    showLevel(level);
  }
  delay(10);
}
