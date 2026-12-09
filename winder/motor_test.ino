// Motor test. No lead screw needed: the traverse motor just turns its bare shaft.
// Wiring (same as the winder): spindle driver STEP=D2 DIR=D3, traverse driver STEP=D4 DIR=D5, ENABLE=D8 (LOW = on).
// 1/16 microstepping (MS1, MS2, MS3 all to 5 V). Set Vref to 0.64 V first. Serial Monitor at 115200.
// Put tape or a pen dot on each shaft to count turns. Power the 12 V supply BEFORE you upload, and never unplug a motor while it is on.

const uint8_t SP_STEP = 2, SP_DIR = 3, TR_STEP = 4, TR_DIR = 5, EN = 8;
const uint16_t STEPS_PER_REV = 3200;

void pulse(uint8_t pin) { digitalWrite(pin, HIGH); delayMicroseconds(5); digitalWrite(pin, LOW); }

// turn one motor: revs turns, us = microseconds per step (about 300 us is 60 RPM; use 1000 for about 19 RPM)
void turn(uint8_t stepPin, uint8_t dirPin, bool fwd, float revs, uint16_t us) {
  digitalWrite(dirPin, fwd ? HIGH : LOW);
  delayMicroseconds(10);
  uint32_t n = (uint32_t)(revs * STEPS_PER_REV);
  for (uint32_t i = 0; i < n; i++) { pulse(stepPin); delayMicroseconds(us); }
}

// both motors together, same speed (like the winder, but the traverse is 1:1 here)
void both(bool fwd, float revs, uint16_t us) {
  digitalWrite(SP_DIR, fwd ? HIGH : LOW);
  digitalWrite(TR_DIR, fwd ? HIGH : LOW);
  delayMicroseconds(10);
  uint32_t n = (uint32_t)(revs * STEPS_PER_REV);
  for (uint32_t i = 0; i < n; i++) { pulse(SP_STEP); pulse(TR_STEP); delayMicroseconds(us); }
}

void setup() {
  Serial.begin(115200);
  pinMode(SP_STEP, OUTPUT); pinMode(SP_DIR, OUTPUT);
  pinMode(TR_STEP, OUTPUT); pinMode(TR_DIR, OUTPUT);
  pinMode(EN, OUTPUT); digitalWrite(EN, HIGH);
  delay(2000);
  Serial.println(F("Motor test: spindle, traverse, then both together. Repeats."));
  digitalWrite(EN, LOW);
}

void loop() {
  Serial.println(F("SPINDLE (D2/D3): 1 turn forward"));  turn(SP_STEP, SP_DIR, true, 1.0, 300);  delay(500);
  Serial.println(F("SPINDLE: 1 turn back"));             turn(SP_STEP, SP_DIR, false, 1.0, 300); delay(1500);

  Serial.println(F("TRAVERSE (D4/D5): 1 turn forward")); turn(TR_STEP, TR_DIR, true, 1.0, 300);  delay(500);
  Serial.println(F("TRAVERSE: 1 turn back"));            turn(TR_STEP, TR_DIR, false, 1.0, 300); delay(1500);

  Serial.println(F("BOTH: 3 turns forward at 60 RPM"));  both(true, 3.0, 312);  delay(500);
  Serial.println(F("BOTH: 3 turns back"));               both(false, 3.0, 312); delay(3000);
}
