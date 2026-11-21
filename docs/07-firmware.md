# 07 – Firmware (control logic specification)

**Status: the firmware for the 4-coil launcher has not been written yet.** This page records the control logic agreed across the chats so whoever writes it has a complete spec. Pin numbers follow [doc 03](03-electronics.md).

The only Arduino code run so far was a single-coil test sketch in Falstad's AVR8js simulator (chat "Arduino Nano circuit simulation"): wait 800 ms, wait 200 ms, pulse the gate for 10 ms, wait 1000 ms, repeat. That sketch predates the 4-coil design and its pin map.

---

## 1. Pins

| Pin | Direction | Function |
|---|---|---|
| D2, D3, D4, D5 | input | Beams 1–4 (10 k external pull-ups; receiver is open-collector) |
| D10 | input | Optional entry beam (before coil 1) |
| D6, D7, D8, D9 | output | Coil 1–4 gates (via 100 Ω; 10 k pull-downs keep them off at boot) |
| A0 | analog in | Bank voltage: V_bank = ADC × 5 / 1023 × 11 |
| D13 | output | Ready LED |
| D0/D1 | — | Leave free for USB serial (debug output) |

D2 and D3 are the Nano's hardware-interrupt pins; D4, D5 and D10 can use pin-change interrupts or fast polling. At ~3 m/s the car moves 3 mm per millisecond, so polling every ~100 µs is ample.

## 2. Timing rule

For each coil *n*:
- **Switch on** when the magnet stack centre is **50 mm before** the coil centre.
- **Switch off** when it is **5 mm before** the coil centre (45 mm of travel).

If a beam sits exactly at (coil centre − 50 mm + d), where d is the distance from the car's nose to the magnet centre, the coil turns on the instant the beam breaks. Otherwise the Nano waits:

```
delay_on  = (distance from beam to the 50-mm-before point) / speed
pulse_len = 45 mm / speed           (≈ 24 ms at 1.9 m/s, ≈ 15 ms at 3 m/s)
```

**Speed** comes from the time between consecutive beam breaks over their known spacing (entry beam → beam 1 for coil 1; beam 1 → beam 2 for coil 2, etc.). Without the entry beam, coil 1 uses a fixed pulse (~24 ms at 1.9 m/s). Updating speed at each beam lets later pulses absorb shot-to-shot variation — important because the landing window is only ±2 %.

**Safety limits in code:** cap every pulse at a maximum (e.g. 40 ms) so a stuck beam or bad speed reading can't hold a coil on; never turn on two coils whose beams haven't both been reached in order; turn all gates off at startup before anything else.

## 3. State machine (pseudocode)

```
setup:
    all gate pins LOW, as outputs
    beam pins as inputs
    Serial at 115200 for debugging

loop:
    WAIT_READY:
        v = read A0, convert to bank volts
        if v >= V_READY (slightly below the comparator trip point): LED on, go to ARMED
    ARMED:
        wait for entry beam (or beam 1) to break; record time t0
    for n in 1..4:
        wait for beam n to break; record time tn
        speed = beam_spacing / (tn − t(n−1))      # fall back to default for coil 1 if no entry beam
        wait delay_on(n, speed)
        gate n HIGH
        wait min(45 mm / speed, MAX_PULSE)
        gate n LOW
    log speeds, bank voltage before/after to Serial
    LED off; go to WAIT_READY
    timeout: if a beam never breaks within ~1 s, turn all gates off and reset to WAIT_READY
```

Pulses of adjacent coils may overlap in time (coil n+1 can start while coil n is finishing); the code must handle each coil's on/off times independently (e.g. a small scheduler using `micros()`), not with blocking `delay()` calls.

## 4. Test sketches needed for bring-up

1. **Beam/ADC monitor:** print the state of every beam and the bank voltage from A0 several times a second. Confirms beam polarity (usually LOW = beam unbroken, HIGH = broken — VERIFY) and that A0 matches a meter.
2. **Single-coil pulse:** with the supply turned down to ~18 V, pulse one coil for 20 ms on command with a steel screw near it. Repeat for each coil.
3. **Coils-off timing:** log the car's speed between beams with all coils disabled — this measures the spiral loss.
4. **Full launch:** the state machine above, with pulse timing constants editable at the top of the sketch.

## 5. Tuning parameters (expected to be adjusted on the bench)

| Parameter | Starting value |
|---|---|
| Turn-on point | 50 mm before coil centre |
| Turn-off point | 5 mm before coil centre |
| Default coil 1 pulse | ~24 ms |
| Max pulse | ~40 ms (safety) |
| Ready voltage | just below the comparator trip (~18 V) |
| Bank trip point | set with RV1, ~18–19 V expected |
