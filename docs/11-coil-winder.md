# 11 – Automatic coil winder

Source: project notes `coil_winder_build.md` and `coil_winder_bom.md` (both marked updated Dec 2, 2026), plus `coil_winder.ino` and `motor_test.ino` (copies in [`../winder/`](../winder/)). Added Dec 9, 2026.

**Status (updated Dec 9 evening):** electronics are partly bench-tested: the spindle motor turns under the Nano and an A4988, and the traverse motor and its wiring work with the module that is now in the traverse position (details in "Bench log" below). The traverse driver module that first failed has not been replaced or retested. Mechanical parts: designed and checked in CAD (no collisions at either end of carriage travel; printed parts are closed solids) and in a step-count simulation (200.0 turns, 19.6 mm traverse per layer, 7 full layers plus 4 turns). **There is no record that anything mechanical is printed. `coil_winder.ino` has not been run on a real Nano; a separate Serial-controlled test sketch (`motor_test_serial.ino`) has.** The CAD, STL and 3MF files were delivered in a chat zip (`coil_winder_package.zip`) and are not in this repo.

> **Hand-winding alternative (Nov 26-27):** a printed drum spindle for a cordless drill (M3 hardware only) was printed and assembled by the owner; see [doc 06 §5b](06-track-and-mechanical.md) and [`cad/winding-spindle/`](../cad/winding-spindle/). No coil is recorded as wound yet.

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

Bought or ordered: 2 × NEMA17, A4988 3-pack, 5→8 mm coupler 2-pack, 8 mm × 150 mm rods 2-pack, LM8UU 10-pack. **Bought Dec 2 per the owner, not yet arrived (as of the Dec 2 note):** T8 lead screw, 8 mm lead, 150 mm, with brass flange nut. 16 M3 nuts ordered Nov 25. Estimated cost for the bought and ordered parts: about $33–45. Still to find: 1 pushbutton. Full fastener list and print plates are in the build packet (two H2D plates, PETG, 0.2 mm layers; carriage printed first as the tight-tolerance fit test).

## Bench log (owner's reports in chat)

- **Dec 2:** the 8 mm lead (4-start) T8 lead screw was bought (the owner said so in chat; it had not arrived). Motor wire mapping and a 3.6 ohm per-coil reading were checked. Vref on one board was set to 0.35 V (about 0.44 A with R100 resistors).
- **Dec 3:** with `motor_test.ino` no motor turned. Measured: VMOT 12 V on both drivers, VDD 5 V, STEP pulses present, Nano running. ENABLE was tied to GND, RESET and SLEEP were raised to 5 V, and a direct ground wire from the 12 V supply to each driver was added; the shafts were still free when the session ended. A SLEEP pin reading 3.15 V is marginal for logic high (threshold about 3.5 V on a 5 V VDD).
- **Dec 8:** the spindle motor turns. The traverse motor stayed free even though VMOT, VDD, EN, SLEEP/RESET, Vref and STEP (about 2.36 V average on the meter, so pulses arrived) all matched the working driver. The owner had melted the plastic around MS1-MS3 on that module with a soldering iron; EN to MS1 read 5 V (so no bridge between them). Swapping the two driver modules made the traverse motor turn, so the traverse motor, its plug and wiring are fine and the module that was in the traverse position is the suspect. What the suspect module does in the spindle position was not reported. The owner has no spare driver (the A4988 3-pack is in use, per the owner).
- The upload error "not in sync" (resp=0x00 or 0x4d) was fixed each time by Tools > Processor > ATmega328P (Old Bootloader).
- **Replacement driver:** not confirmed. Candidates suggested in chat: High Plains Filament, 12208 Canyon Dr, Amarillo (3D printer parts; stock not confirmed), borrowing one from the lab, or ordering an A4988. If a DRV8825 is used, Vref = 0.5 x current, and MS1-MS3 all high gives 1/32 stepping, not 1/16; for 1/16 tie MS3 to 5 V and MS1, MS2 to GND. Fallback if the traverse is not working: run the spindle and guide the wire by hand.

## Production wiring checklist

An interactive wiring checklist for the winder (private claude.ai artifact, owner only: https://claude.ai/artifact/UnsY9xN86NemB5cxnwx4x5) lists 73 wires, 10 parts, continuity checks and bring-up steps. The board drawing is a layout on a 31 x 26 hole grid made by the assistant, not a record of how the owner's board is physically wired. It encodes: RESET, SLEEP and MS1-MS3 of both drivers to 5 V (1/16 stepping), ENABLE from Nano D8 to both EN pins (not tied to GND; GND is only for testing), a direct ground wire per driver, a 100 uF cap per driver across VMOT and GND (stripe to GND), 7 V buck output to Nano VIN, STEP/DIR on D2-D5 and the start button on D6. USB and the 12 V supply should not both power the Nano unless a Schottky diode is in the 7 V line. A suggested Vref for production is about 0.5 V (never above 0.64 V). It has a button that mirrors the board so EN sits top-left. Open: the pad layout and MS tie-offs are assumptions to compare with the actual build.

## To verify on the bench

1. T8 nut flange holes: a 16 mm circle at 45° (about 11.3 mm apart in a square) is assumed. Measure before printing the carriage.
2. LM8UU outside diameter (15 mm assumed); the bearing should press into the carriage and the rod slide through.
3. Spool center hole (stand peg is 22 mm).
4. Replace or retest the traverse driver module; Vref on each driver; run `winder/motor_test_serial.ino` option 3 (both motors) and then `coil_winder.ino` as a dry run without wire.
5. `WIRE_MM` and `BACKLASH_STEPS` on the first coil.
