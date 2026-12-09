// Motor test, one motor at a time. Open the Serial Monitor at 9600 baud and send:
//   1 = spindle (D2 STEP, D3 DIR)
//   2 = traverse (D4 STEP, D5 DIR)
//   3 = both together
// Each run: 1 rev forward, a short pause, 1 rev back.
// Run on the owner's Nano on Dec 8, 2026 (Arduino IDE needed Tools > Processor > ATmega328P (Old Bootloader) to upload).
const int S_STEP = 2, S_DIR = 3;   // spindle driver
const int T_STEP = 4, T_DIR = 5;   // traverse driver
const int EN = 8;                  // active LOW, goes to both EN pins
const int STEPS_PER_REV = 3200;    // 1/16 microstepping (MS1-3 tied to 5 V)
const int STEP_US = 500;           // half-period; about 1 ms/step = about 19 RPM

void pulse(int a, int b) {         // b = -1 for a single motor
  digitalWrite(a, HIGH);
  if (b >= 0) digitalWrite(b, HIGH);
  delayMicroseconds(STEP_US);
  digitalWrite(a, LOW);
  if (b >= 0) digitalWrite(b, LOW);
  delayMicroseconds(STEP_US);
}

void run(int stepA, int dirA, int stepB, int dirB, int revs) {
  digitalWrite(dirA, HIGH);
  if (dirB >= 0) digitalWrite(dirB, HIGH);
  for (long i = 0; i < (long)STEPS_PER_REV * revs; i++) pulse(stepA, stepB);
  delay(500);
  digitalWrite(dirA, LOW);
  if (dirB >= 0) digitalWrite(dirB, LOW);
  for (long i = 0; i < (long)STEPS_PER_REV * revs; i++) pulse(stepA, stepB);
}

void setup() {
  Serial.begin(9600);
  pinMode(S_STEP, OUTPUT); pinMode(S_DIR, OUTPUT);
  pinMode(T_STEP, OUTPUT); pinMode(T_DIR, OUTPUT);
  pinMode(EN, OUTPUT);
  digitalWrite(EN, LOW);           // drivers on
  Serial.println("Send 1 = spindle, 2 = traverse, 3 = both");
}

void loop() {
  if (!Serial.available()) return;
  char c = Serial.read();
  if (c == '1') { Serial.println("Spindle: 1 rev forward, 1 back"); run(S_STEP, S_DIR, -1, -1, 1); }
  else if (c == '2') { Serial.println("Traverse: 1 rev forward, 1 back"); run(T_STEP, T_DIR, -1, -1, 1); }
  else if (c == '3') { Serial.println("Both: 1 rev forward, 1 back"); run(S_STEP, S_DIR, T_STEP, T_DIR, 1); }
  else return;
  Serial.println("Done. Send 1, 2 or 3.");
}
