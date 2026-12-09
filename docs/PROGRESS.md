# Progress log

Dated entries, newest first. Each entry records only what the project notes and chats support. Performance numbers remain model estimates until bench tests replace them.

## 2026-12-09

**Why this entry is manual:** the scheduled daily runs on Dec 2, 3, 4, 5 and 7 could not access this repository (it was not enabled for the session, a scheduled run cannot attach repos, and on Dec 4, 5 and 7 the GitHub token was reported invalid). The repo was attached with push access in an interactive chat and the backlog was synced here. This entry covers Nov 24 to Dec 9. Project docs were last modified Dec 3 (`motor_test.ino`); the Dec 4, 5 and 7 checks found no further progress.

### Changed since the Nov 24 entry
- **Automatic coil winder designed** (new [doc 11](11-coil-winder.md); sketches in [`winder/`](../winder/)): Nano, 2 × NEMA17, 2 × A4988; 200 turns of 22 AWG, 20 mm wide, 28 turns per layer.
- **Dec 2:** the lead screw in the build packet and code is the T8 with 8 mm lead (4 starts): `LEAD_MM = 8.0`, `BACKLASH_STEPS = 60`, 280 traverse steps per spindle turn. The build packet says it is ordered, not yet arrived. Added motor wire colors, an A4988 pin table, Vref 0.64 V (R100 boards) and `motor_test.ino`.
- Winder parts bought or ordered: motors, A4988s, coupler, rods, bearings; 16 M3 nuts ordered Nov 25. Estimate for the bought and ordered parts: about $33–45 (doc 04).
- **Tube problems after the plate 6 print (Nov 21), recorded in the Nov 24 tube handoff** (doc 06 §4c): the snap-tongue joint is loose, the tube_A latch arms broke during support removal, and the U-channel to round tube change is abrupt.
- Docs 04, 06 and 09 updated; README status and map updated.

### Built / printed so far (per the project docs)
- **Printed:** plates 2–4 (feeder, spiral, U-turn, tube_A), `tray_wide_half`, and plate 6 (with the problems above).
- **Cleared to print, no record that they have been:** `spiral_02`, `sp2_cap1`.
- **No record of printing:** plates 7–8; `spiral_18` (plate 9) is on hold.
- **Winder:** checked in CAD and a step-count simulation (200.0 turns, 19.6 mm traverse per layer). Nothing printed or powered on; code not run on a real Nano; no record `motor_test.ino` has been run.
- **Launcher electronics:** nothing built. No coil wound or tested. No firmware.

### Open issues (see doc 09)
1. Redesign the tube_A/tube_B joint (V-band flange, printed M6 bolts, union nut, heat-set M3 inserts).
2. Strengthen the latch arms, change the print orientation, support gap 0.3 mm or more; add a 60–80 mm taper at the U-channel to tube transition.
3. `spiral_18` on hold until the latch arms are final; saddle and strap move about 15 mm if the flange grows.
4. Winder lead screw conflict: the project BOM file still lists a Tr8x2; the build packet and sketch use the 8 mm lead T8 (doc 04, doc 09 §C.8).
5. Winder: verify the T8 nut hole spacing, LM8UU outside diameter, spool hole size, fit tolerances and A4988 Vref; find 1 pushbutton.
6. Carried over from Nov 24: IRF9540N still to buy, car vs 40 mm bore, coil positions and stand, instructor sign-off, firmware.

### Next steps
1. Decide the tube joint and revise the parts.
2. Set Vref and run `motor_test.ino`.
3. Measure the T8 nut when it arrives, then print and test-fit the winder carriage before the other winder parts.
4. Continue the Nov 24 list (buy IRF9540N, PVC and base; print the narrower car; wind and test coil 1; build the charger and comparator).

Not compared in this entry: the README key numbers match `coil_launcher_design_summary.md` (checked Dec 9). `track_v2.step` was not opened.

## 2026-11-24

**Why this entry is manual:** the scheduled 6:34 AM task could not reach the repository (GitHub reported access not enabled for that session, and a scheduled run cannot attach a repo). This update was made in an interactive chat after attaching the repo with push access. Entries for Nov 21–23 were not written at the time, so this one covers Nov 20 to Nov 24.

### Changed since the Nov 20 documentation
- **Tube redesign synced** (doc 06 §4a): `spiral_18` reprint with latch sockets, `tube_A` latched to it, `tube_B` snap collar, tube saddle + strap. CAD only, not printed. Plates 6 and 9.
- **Wooden base and screws** (doc 06 §4b): base about 1340 × 490 mm (estimate); about 36 #6 self-tapping screws.
- **Wiring diagram updates** (doc 03): Nano header order corrected (VIN is at the end away from USB); breadboard vs. no-breadboard split; Q1 + R12 moved onto the breadboard; perfboard plan for the owner's 26 × 31 hole board; sheet 13 back view; interactive build checklist (85 wires, 42 parts); U6 moved one hole toward the Nano (nets not re-traced after the move).
- **Open issues refreshed** (doc 09): tube latch item changed from "in progress" to "redesigned, untested"; added Nano-order, perfboard and board-size items.

### Built / printed so far
- **Printed:** plates 2–4 (feeder, spiral, U-turn, old tube_A) and `tray_wide_half`. The old tube_A is superseded by the redesign.
- **In CAD only (not printed):** `spiral_02`, `tray_neck_half`, redesigned tube_A / tube_B / `spiral_18`, tube saddle and strap, 17 PVC support pieces (plates 6–9).
- **Electronics:** nothing built. No coil wound or tested. No firmware.

### Open issues (see doc 09)
1. IRF9540N (Q1) still has to be bought.
2. Car vs. 40 mm round bore: a narrower printed car (~24–26 mm wide) is planned; wheel/axle ideas (printed wheels, polished rod axles, Nyoil) are only notes. Nail diameter not chosen.
3. Tube joint, latch fit, snap forces and crush-rib fit are untested.
4. Coil positions along the barrel and the coil stand are not decided or designed.
5. Instructor sign-off on the LM393 + TL431 comparator loop is still needed.
6. Firmware not written (spec in doc 07).

### Next steps
1. Buy the IRF9540N, PVC pipe, screws and the wooden base.
2. Print tube_A + tube_B (joint test), then `spiral_18` + tube_A (latch test); print one PVC foot to test the crush-rib fit.
3. Print the narrower car and check it in the tube and on the spiral.
4. Wind and test coil 1; build the charger + comparator and run bring-up steps 1–2.
5. Write the beam/ADC monitor sketch, then the full firmware.
6. Measure coils-off speed and coil force, update the simulator, set the trip point.

## 2026-11-20
Initial documentation: README and docs 01–10 compiled from the project notes and every chat to that date.
