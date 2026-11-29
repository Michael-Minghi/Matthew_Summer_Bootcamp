/*
  Exercise 1 - Blink your name in Morse code
  No wiring: it uses the small LED on the board (marked "L").

  You'll practise: setup() and loop(), digitalWrite, delay, functions, arrays, text.

  Steps:
    1. Upload it as it is (Arduino IDE: choose your board and port at the top, click the
       arrow). The LED blinks "SOS" - but only the dots, because dash() is empty.
    2. TODO 1: write dash(): like dot(), but the LED stays on for 3 units.
    3. TODO 2: change MESSAGE to your name (capital letters A-Z and spaces).
    4. TODO 3: open the Serial Monitor (magnifier icon, top right; set it to 115200 baud).
       Each letter is printed as it blinks. Make it print the code too, e.g. "M --".
  Done when: someone can decode your name with a Morse chart.

  Morse timing: dot = 1 unit, dash = 3 units, gap inside a letter = 1,
  gap between letters = 3, gap between words = 7.
*/

const int LED_PIN = LED_BUILTIN;  // pin 13 on an Uno
const int UNIT_MS = 200;          // length of one dot, in milliseconds

const char MESSAGE[] = "SOS";     // TODO 2: your name

const char* MORSE[26] = {
  ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
  "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
};

void dot() {
  digitalWrite(LED_PIN, HIGH);
  delay(UNIT_MS);
  digitalWrite(LED_PIN, LOW);
  delay(UNIT_MS);  // the gap after every symbol
}

void dash() {
  // TODO 1: LED on for 3 units, then off for 1 unit
}

void blinkLetter(char letter) {
  if (letter == ' ') {
    delay(UNIT_MS * 4);  // between words: 7 units (3 were already waited after the last letter)
    return;
  }
  if (letter < 'A' || letter > 'Z') {
    return;  // skip anything we don't have a code for
  }
  const char* code = MORSE[letter - 'A'];  // 'A' is number 65, so 'C' - 'A' = 2
  Serial.print(letter);
  // TODO 3: also print the code
  Serial.println();
  for (int i = 0; code[i] != '\0'; i++) {
    if (code[i] == '.') {
      dot();
    } else {
      dash();
    }
  }
  delay(UNIT_MS * 2);  // between letters: 3 units (1 already waited after the last symbol)
}

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  for (int i = 0; MESSAGE[i] != '\0'; i++) {
    blinkLetter(MESSAGE[i]);
  }
  delay(UNIT_MS * 7);  // pause before repeating
}
