// Cheap automatic coil winder: Nano + 2x A4988 + 2x NEMA17 (spindle + lead-screw traverse)
// Winds TURNS turns of wire in layers, reversing the traverse at each layer end.
//
// Wiring (A4988 MS1/MS2/MS3 all tied to 5V = 1/16 microstep, on both drivers):
//   D2 spindle STEP   D3 spindle DIR
//   D4 traverse STEP  D5 traverse DIR
//   D8 ENABLE (both drivers, LOW = on)
//   D6 START/STOP button to GND (internal pull-up)
// Taping: normally you only tape the finished coil. PAUSE_AFTER_LAYER = true stops after every layer if you ever want to tape between layers.
// Before pressing START: slide the carriage by hand so the wire guide sits at the LEFT flange
// (motors are disabled when idle, so the lead screw turns freely). Tape the wire start to the mandrel.

#include <Arduino.h>
// (millis() and LED pin 13 come from the Arduino core)

// ---------- settings to tune ----------
const uint16_t TURNS          = 200;     // total turns
const float    WIRE_MM        = 0.70;    // 22 AWG enamelled: ~0.67-0.72 mm. Tune so 28 turns fill 20 mm
const float    WIDTH_MM       = 20.0;    // coil width (flange gap)
const float    LEAD_MM        = 8.0;     // lead screw travel per revolution: 8.0 for your 4-start T8 (use 2.0 for a Tr8x2)
const uint16_t STEPS_PER_REV  = 3200;    // 200 full steps x 16 microsteps (both motors)
const uint16_t RPM            = 60;      // winding speed (60 is gentle on thin wire; 120 max)
const bool     SPINDLE_DIR    = HIGH;    // flip if it winds the wrong way
const bool     TRAVERSE_DIR_R = HIGH;    // direction that moves the guide away from the left flange
const uint16_t BACKLASH_STEPS = 60;      // extra traverse steps at each reversal (nut play; 60 steps = 0.15 mm on an 8 mm lead)
const bool     PAUSE_AFTER_LAYER = false; // optional: true stops after every layer (D13 blinks, press START). Normally off: tape only at the end
// --------------------------------------

const uint8_t SP_STEP = 2, SP_DIR = 3, TR_STEP = 4, TR_DIR = 5, EN = 8, BTN = 6;

// traverse microsteps per spindle revolution (one wire pitch)
const float TR_PER_REV = (WIRE_MM / LEAD_MM) * STEPS_PER_REV;   // 0.70/8*3200 = 280
const uint8_t TURNS_PER_LAYER = (uint8_t)(WIDTH_MM / WIRE_MM);  // 28

void pulse(uint8_t pin) { digitalWrite(pin, HIGH); delayMicroseconds(4); digitalWrite(pin, LOW); }

bool stopRequested() { return digitalRead(BTN) == LOW; }

// Release the motors, blink D13 and wait for one button press. The mandrel can be turned by hand while paused.
void pauseForTape() {
  digitalWrite(EN, HIGH);
  Serial.println(F("PAUSED: tape the layer, press START to continue"));
  delay(300);
  while (stopRequested()) {}                       // let go of the button first
  delay(300);
  while (!stopRequested()) { digitalWrite(13, (millis() / 300) % 2); }
  digitalWrite(13, LOW);
  delay(300);
  while (stopRequested()) {}
  delay(300);
  digitalWrite(EN, LOW);
}

void wind() {
  digitalWrite(EN, LOW);
  digitalWrite(SP_DIR, SPINDLE_DIR);
  bool trDir = TRAVERSE_DIR_R;
  digitalWrite(TR_DIR, trDir);

  const uint32_t fastDelay = 60000000UL / ((uint32_t)RPM * STEPS_PER_REV);  // us per spindle step
  float trAccum = 0;
  uint16_t turn = 0, layerTurn = 0, layer = 1;
  bool softStart = true;

  while (turn < TURNS) {
    // soft start over the first turn, then run at full speed
    uint32_t d = softStart ? fastDelay * 3 : fastDelay;
    softStart = false;
    for (uint16_t s = 0; s < STEPS_PER_REV; s++) {
      pulse(SP_STEP);
      trAccum += TR_PER_REV;
      if (trAccum >= STEPS_PER_REV) {            // Bresenham-style: traverse keeps exact pitch
        trAccum -= STEPS_PER_REV;
        pulse(TR_STEP);
      }
      delayMicroseconds(d - 4);
    }
    turn++; layerTurn++;
    if (layerTurn >= TURNS_PER_LAYER && turn < TURNS) {   // end of layer: reverse
      if (PAUSE_AFTER_LAYER) { pauseForTape(); softStart = true; }
      layerTurn = 0; layer++;
      trDir = !trDir;
      digitalWrite(TR_DIR, trDir);
      for (uint16_t b = 0; b < BACKLASH_STEPS; b++) { pulse(TR_STEP); delayMicroseconds(600); }
    }
    Serial.print(F("turn ")); Serial.print(turn); Serial.print(F("  layer ")); Serial.println(layer);
    if (stopRequested()) { Serial.println(F("stopped")); break; }
  }
  digitalWrite(EN, HIGH);                          // release motors
  Serial.println(F("done: wrap the outer tape, then remove flange B"));
}

void setup() {
  Serial.begin(115200);
  pinMode(SP_STEP, OUTPUT); pinMode(SP_DIR, OUTPUT);
  pinMode(TR_STEP, OUTPUT); pinMode(TR_DIR, OUTPUT);
  pinMode(EN, OUTPUT); digitalWrite(EN, HIGH);
  pinMode(BTN, INPUT_PULLUP);
  Serial.println(F("Ready. Position guide at left flange, press START."));
}

void loop() {
  if (stopRequested()) {
    delay(300);                                   // debounce
    while (stopRequested()) {}                    // wait for release
    delay(300);
    wind();
    while (stopRequested()) {}
    delay(500);
  }
}
