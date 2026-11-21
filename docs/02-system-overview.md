# 02 – System overview

This page explains how the whole machine works, from the car leaving the landing tray to the car landing again. Details of each subsystem are in docs 03–07.

## 1. The physical loop

```
            ┌───────────── return path (5° slope) ─────────────┐
            │                                                   │
   landing tray (funnel) ──► 180° U-turn ──► feeder rail ──► top of spiral
            ▲                                                   │
            │  ballistic flight                                 ▼
            │  305 mm across, 305 mm up                  spiral: R 120 mm,
            │                                            1.5 turns at 18.5°
      muzzle ◄── launch tube: 65°, 176 mm, 4 coils ◄──── bottom of spiral
```

1. The car sits on the landing tray (pad floor about z = 515 mm in the CAD frame) and rolls down the 5° return path: tray → U-turn → feeder → top of the spiral.
2. It descends the spiral (radius 120 mm, 18.5° pitch, 46 mm wide channel) and enters the launch tube at the bottom. Total drop from the tray to the start of the straight barrel is about **453 mm**.
3. Inside the **65° launch tube**, four coils spaced along the barrel each give the car's magnets a pull.
4. The car leaves the muzzle at about **2.95 m/s**, flies in a ballistic arc, and lands on the tray, whose open front edge is **305 mm across and 305 mm up** from the muzzle centre.
5. Repeat. The car's round trip is about 2 s, which sets how fast the bank must recharge.

## 2. Where the energy comes from

| Source | Energy | Notes |
|---|---|---|
| Gravity (car falls ~290 mm net from tray to muzzle) | Most of the launch energy | The car starts above the muzzle, so the coils only top up |
| Losses on the spiral and return path | −25 % to −40 % (guess) | Wheels, joints, bends. Biggest unknown. |
| Coils | +0.11 J (25 % loss) to +0.16 J (50 % loss) | Required coil work per shot |
| Capacitor bank draw | ~9–11 J per shot | Coil efficiency is only ~1–2 % |

Without coils the car leaves the muzzle at ~1.9 m/s (25 % loss) or ~1.5 m/s (40 % loss). It needs 2.90–3.02 m/s to land on the pad.

## 3. The electrical system

There are four functional blocks, all sharing one star ground at the capacitor bank's negative terminal:

### a) Charging (analog, the "linear IC" part)
- A **30 V bench supply** (current limit 1 A, 1 A fuse) feeds a **P-channel MOSFET** high-side switch.
- When the switch is on, **four LM317 regulators wired as constant-current sources** (1.25 V across 8.2 Ω → 0.152 A each, 0.6 A total) charge the bank through a **1N5822 Schottky** diode that stops the bank back-feeding the regulators.
- An **LM393 comparator** compares a divided-down copy of the bank voltage with a **TL431 2.5 V reference**. While the bank is below the set point, the comparator output is high, a **TIP122** Darlington pulls the P-FET gate down and charging continues. At the set point, the output goes low, the P-FET turns off and charging stops. A 1 M feedback resistor gives ~0.3 V of hysteresis, so charging restarts when the bank sags ~0.3 V.
- A 10-turn pot sets the trip point anywhere from 15 V to 27.5 V. **The bank voltage is the launch-power control**: about 0.05 m/s of muzzle speed per volt, so the landing window is about 2.4 V wide.

### b) Energy storage
- **10 × 4700 µF 35 V electrolytics in parallel** (47 mF). At 24 V that's ½CV² ≈ 13.5 J.
- A bleeder of five 10 k resistors in parallel (2 k) drains it in about 8 minutes when the supply is off.
- A 20 A fuse sits in the BANK+ lead to the coils.

### c) Coil stages (×4)
- Each coil's top end connects to BANK+; its bottom end goes to the drain of its own **IRLZ44N** logic-level MOSFET; the source goes to BANK−.
- A **1N5408** flyback diode across each coil (stripe toward BANK+) gives the coil current somewhere to go when the MOSFET turns off, protecting the MOSFET from the inductive spike.
- The Nano drives each gate through 100 Ω; a 10 k gate-to-source pull-down keeps the coil off while the Nano boots or if it's unplugged.

### d) Control
- An **LM2596 buck module** steps 30 V down to 7.0 V for the Nano's VIN.
- Four **IR break-beam** pairs across the tube (one just upstream of each coil, plus an optional entry beam) feed Nano pins D2–D5 (and D10).
- The Nano drives coil gates on D6–D9 and reads the bank voltage on A0 through a 100 k / 10 k divider.

## 4. One shot, step by step

1. **Charge.** The bank charges at 0.6 A until the comparator trips at the set point (e.g. 18.5 V). From ~13 V back to 24 V takes about 0.9 s; from empty about 1.9 s.
2. **Ready.** The Nano sees the bank voltage on A0 and lights the onboard LED (D13).
3. **Detect.** The car breaks beam 1. If the optional entry beam is fitted, the Nano measures the car's speed between the entry beam and beam 1.
4. **Fire coil 1.** The coil is switched on when the magnet stack is ~50 mm before the coil centre and off ~5 mm before the centre (45 mm of travel, ~24 ms at 1.9 m/s). Switching off before the centre matters: if current is still flowing when the magnet passes the centre, the coil pulls it backwards.
5. **Fire coils 2–4** the same way, each triggered by its own beam. The pulses overlap in time because each coil starts while the previous is still finishing. The Nano can use the measured speed between beams to adjust the later pulses and absorb shot-to-shot variation.
6. **Recover.** The bank sags to ~13 V. Each coil absorbs ~3 J of heat per shot (~1.6 W average at one shot per 2 s). The comparator restarts charging.

## 5. Why it's built this way (key design decisions)

| Decision | Reason |
|---|---|
| Car rolls down first instead of launching from rest | Coil efficiency is 1–2 %; gravity provides most of the energy |
| Four coil stages, three magnets, 22 AWG | One coil/one magnet falls ~187 mm short in the model; the force estimate is uncertain by 2–3× so margin is needed |
| Low voltage (≤ 27.5 V) bank | Safe to handle (no shock hazard below ~50 V), simple LM317 charger, 35 V caps |
| IR break-beams instead of Hall sensors | Immune to the coils' magnetic field; no sensing magnet needed |
| Comparator cut-off on the bank | Repeatable launch energy; the landing window is only ±2 % in speed |
| Microcontroller timing | Pulse delay and width are code constants; tuning is a re-upload, not a trimmer hunt |
| Snap-latch printed track, PVC supports | Glue-free, re-assemblable; printed tall columns split between layers |
