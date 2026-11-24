# Progress log

Dated entries, newest first. Each entry records only what the project notes and chats support. Performance numbers remain model estimates until bench tests replace them.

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
