# 11 – Automatic coil winder

Source: project notes `coil_winder_build.md` and `coil_winder_bom.md` (both marked updated Dec 2, 2026), plus `coil_winder.ino` and `motor_test.ino` (copies in [`../winder/`](../winder/)). Added Dec 9, 2026.

**Status:** designed and checked in CAD (no collisions at either end of carriage travel; printed parts are closed solids) and in a step-count simulation (200.0 turns, 19.6 mm traverse per layer, 7 full layers plus 4 turns). **Nothing is printed or powered on. The code has not been run on a real Nano. There is no record that `motor_test.ino` has been run.** The CAD, STL and 3MF files were delivered in a chat zip (`coil_winder_package.zip`) and are not in this repo.

## What it does

A Nano drives two NEMA17 steppers through two A4988 drivers in lockstep. One motor spins the mandrel. The other turns a lead screw that moves the wire guide one wire width per turn and reverses every 28 turns. It winds the launcher's 200-turn, 22 AWG, 20 mm wide coil without hand counting, replacing the drill-driven jig in [doc 06 §5](06-track-and-mechanical.md) (which is still documented there).

## Key settings (`winder/coil_winder.ino`)

| Setting | Value | Note |
|---|---|---|
| `TURNS` | 200 | |
| `WIRE_MM` | 0.70 | tune on the first coil (28 turns should fill 20 mm) |
| `WIDTH_MM` | 20.0 | 28 turns per layer |
| `LEAD_MM` | 8.0 | T8 lead screw, 8 mm lead (4 starts); use 2.0 only for a Tr8x2 |
| `BACKLASH_STEPS` | 60 | 0.15 mm on the 8 mm lead; try 40–120 |
| `RPM` | 60 | about 4 minutes per coil |
| Microstepping | 1/16 (MS1–3 to 5 V) | 3200 steps/rev; 280 traverse steps per spindle turn |

Nano pins: D2 spindle STEP, D3 spindle DIR, D4 traverse STEP, D5 traverse DIR, D8 ENABLE (LOW = on), D6 start/stop button to GND. 12 V motor supply from the bench supply (**never run the A4988 at 30 V**), 100 µF across VMOT/GND at each driver, Nano from USB or an LM2596 set to 7.0 V.

## Motor and driver details

- Motor: NEMA17 pancake, 1.0 A, 13 N·cm, 5 mm D-shaft; cable colors Black, Green, Red, Blue. Black + Green is one coil, Red + Blue the other.
- A4988 pins: Black → A1 (1A), Green → B1 (1B), Red → A2 (2A), Blue → B2 (2B). If a motor only buzzes, swap the middle two wires.
- Vref = 8 × Rsense × 0.8 A. The owner's boards read R100, so **Vref = 0.64 V** (R068: 0.44 V; R050: 0.32 V).

## Parts

Bought or ordered: 2 × NEMA17, A4988 3-pack, 5→8 mm coupler 2-pack, 8 mm × 150 mm rods 2-pack, LM8UU 10-pack. **Ordered, not yet arrived (as of the Dec 2 note):** T8 lead screw, 8 mm lead, 150 mm, with brass flange nut. 16 M3 nuts ordered Nov 25. Estimated cost for the bought and ordered parts: about $33–45. Still to find: 1 pushbutton. Full fastener list and print plates are in the build packet (two H2D plates, PETG, 0.2 mm layers; carriage printed first as the tight-tolerance fit test).

## To verify on the bench

1. T8 nut flange holes: a 16 mm circle at 45° (about 11.3 mm apart in a square) is assumed. Measure before printing the carriage.
2. LM8UU outside diameter (15 mm assumed); the bearing should press into the carriage and the rod slide through.
3. Spool center hole (stand peg is 22 mm).
4. A4988 Vref, motor wiring (run `motor_test.ino` first), then a dry run without wire.
5. `WIRE_MM` and `BACKLASH_STEPS` on the first coil.
