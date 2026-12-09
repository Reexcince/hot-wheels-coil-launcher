# Progress log

Dated entries, newest first. Each entry records only what the project notes and chats support. Performance numbers remain model estimates until bench tests replace them.

## 2026-12-09 (fourth sync, wiring and capacitor chat work from Nov 22 to Dec 8)

**Why this entry exists:** the earlier Dec 9 syncs were written from the project docs and other chats, but a long chat on the wiring diagram and perfboard produced work that was never written to any project doc. This sync records it from that chat. Dates below are the owner's local dates.

### Changed since the earlier Dec 9 entries
- **Perfboard (doc 03):** U6 and C11 each moved one hole (nets not re-traced); the owner's board is lettered, so every perfboard sheet (11, 12, 13) and the checklist now use column-row letters (columns a–z, aa–ae and rows a–z read from the back; the front view is mirrored), on all four edges; sheet 13 back view; the checklist opens on the back view and gained zoom and pan.
- **IR headers (doc 03):** five emitter headers E1–E5 and five receiver headers B1–B4/BE, hole by hole, wire colors per the guide, advice to use all five beams and that wires can be soldered straight into the holes.
- **Capacitors (doc 03 §3, doc 04, doc 06 §4f, doc 08):** all four coils share one bank; a printable holder was designed (`cad/cap_holder_10.stl`, `cap_holder_20.stl`, generator script; CAD only); the owner has 20 caps and the arithmetic for 20 in parallel was worked out (27 J at 24 V, 3.8 s to charge from empty, 16 min bleed by the 5RC figure) along with the hazard of joining an empty bank to a charged one. Not adopted; the simulator has not been re-run for 20 caps.
- **Op amp question (doc 09 §B):** the design has no true op amp and the Nano has none; the owner needs one for the class and the LM393 is already soldered. An LM358 buffer on the A0 divider was proposed, not decided.
- A chat reply on Dec 8 gave wrong letters for U6 and C11; the diagrams were right. Correct holes: U6 REF/A/K at j-i, i-i, h-i; C11 at l-k and j-k.

### Built / printed so far
No change since the earlier Dec 9 entries. Launcher electronics are not built (the owner has soldered the LM393; nothing else is recorded), no coil has been wound or tested, no firmware, and the capacitor holder has not been printed.

### Open issues (see doc 09)
1. Op amp requirement: ask the instructor what counts; if a true op amp is needed, decide on the LM358 buffer (doc 09 §B).
2. Wire 10 or 20 capacitors; if 20, re-run the simulator and decide how the second bank charges (doc 03 §3).
3. Re-trace the perfboard nets near U6 and C11 before soldering; verify the TL431 and IRF9540N pinouts against the real parts.
4. Everything in the earlier Dec 9 entries (tube v3, winder, IRF9540N, firmware) is unchanged.

### Next steps
1. Check the capacitor can size and lead spacing, then print one holder to test the fit.
2. Look at the IR modules' wire ends to choose between pin headers and soldering directly.
3. Continue the earlier Dec 9 lists.

Not compared in this entry: README key numbers still match `coil_launcher_design_summary.md`. The perfboard layout was checked by script only.

## 2026-12-09 (third sync: tube and spindle work from Nov 24-27)

**Why this entry exists:** the earlier Dec 9 syncs covered the winder, BOM and open-issue backlog and the winder bench results but missed the Nov 24-27 tube chat, so the repo still listed the tube joint as undecided. This entry brings it up to date. Sources: that chat and the project docs; nothing was measured or printed by Claude.

### Changed since the earlier Dec 9 entries
- **Tube v3 designed in CAD** ([doc 06 §4e](06-track-and-mechanical.md), [`cad/tube-v3/`](../cad/tube-v3/)): flat-flange joint with six M3×16 screws and stainless nuts, 70 mm U-channel to round transition, latch arms moved onto `spiral_18` (option B). tube_A, tube_B and the reworked `spiral_18` are single valid solids; STEP and 3MF files made Nov 25. **Not printed, not tested.** Plates 6 and 9 not updated (owner's rule: wait for approval).
- **Car:** the owner said it is a Hot Wheels that cannot be changed (78.7 / 83 L × 29.4 W × 15.5 H mm; wheels 30 mm outside, 6 mm wide; axles 55 mm apart) and that the printed v2 round tube "works super well". Tube OD 44 / ID 40 unchanged. The narrower-car plan is dropped; the owner confirmed these dimensions on Dec 9 and the older figures were removed from the repo.
- **Hand-winding drum spindle** designed, printed and assembled by Nov 27 ([doc 06 §5b](06-track-and-mechanical.md), [`cad/winding-spindle/`](../cad/winding-spindle/)): M3 hardware only, 8 mm hex shank for the drill chuck. A winding procedure was written (7 layers of 28 turns plus 4, about 90 g of copper per coil, calculated). The Ø1.2 mm start-lead hole did not show on the print; drill it out.
- Docs 01, 04, 06, 09, 11 and the README were updated.

### Built / printed so far (per the owner's messages)
- **Printed:** the items listed in the earlier Dec 9 entry, the v2 round tube (reported working), and the drum spindle (assembled).
- **In CAD only:** tube v3 (tube_A, tube_B, `spiral_18` reworked), `spiral_02`, `tray_neck_half`, saddle and strap, PVC supports.
- **Winding:** no coil is recorded as wound or measured.

### Open issues
1. Tube v3 fit tests: arm-to-slot clearance is 0.23 mm in CAD; print `spiral_18` and the tube_A stub first.
2. Board top height at the joint (z = -37 vs "about 20 mm above the board"): owner has not answered (doc 09 §C.11).
3. Roof feather edge (s = 92-97 mm), tube_A lip-down overhang support, saddle and strap position, plates 6 and 9 to update.
4. Car dimensions: confirmed by the owner Dec 9 (doc 06 §1); nothing open.
5. Everything open in the earlier Dec 9 entries (winder driver module, T8 nut checks, IRF9540N, firmware, electronics). The hand-winding spindle is also the fallback if the automatic winder is not ready (the owner's winder deadline was Thu Dec 10).

### Next steps
1. Approve tube v3, then update plates 6 and 9 and print the fit test.
2. Wind and measure coil 1 on the spindle (expect about 1.63 Ω); test whether it slides over tube_B.
3. Decide coil positions along the barrel and design the coil stand.

## 2026-12-09 (second sync, evening)

**Why this entry exists:** the earlier Dec 9 sync (commit 2b8fa9c) was written from the project docs, which were last modified Dec 3. This chat (Dec 2 to Dec 8) contains winder bench results and a wiring revision that were not in any doc. Everything below comes from the owner's reports in chat; measurements are the owner's meter readings.

### Changed since the earlier Dec 9 entry
- **Winder bench progress** (doc 11, Bench log): spindle motor turns from the Nano. Traverse motor and its wiring work with the module now in the traverse position; the module that failed there (plastic melted around MS1-MS3 with a soldering iron, EN to MS1 read 5 V, so no bridge) is suspect and not yet retested in the other slot. No spare driver on hand; replacement not confirmed.
- **Lead screw conflict closed in the repo:** the owner said on Dec 2 that the 8 mm lead (4-start) T8 was the one bought (docs 04, 09).
- **New sketch** [`winder/motor_test_serial.ino`](../winder/motor_test_serial.ino): send 1, 2 or 3 over Serial (9600 baud) to run the spindle, traverse or both. The owner ran it on a real Nano on Dec 8. Upload needed Tools > Processor > ATmega328P (Old Bootloader).
- **Production wiring checklist** (doc 11): 73-wire layout with ENABLE on D8, RESET/SLEEP/MS1-3 to 5 V, direct grounds and VMOT caps. The layout is a drawing, not a record of the physical build.

### Built / printed so far
- Unchanged for the track and tube (see the earlier entry). Winder: electronics partly bench-tested as above; no record of mechanical parts printed; `coil_winder.ino` not yet run on the Nano; no coil wound.

### Open issues (see doc 09)
1. Traverse driver module: retest in the spindle slot or replace; the winder deadline the owner gave was Thursday Dec 10, with hand-guiding the wire as the fallback.
2. Everything in the Dec 9 list still stands (tube joint, latch arms, `spiral_18`, T8 nut and bearing checks, IRF9540N, firmware).

### Next steps
1. Get a working second A4988 (borrow, buy locally or order), set Vref (about 0.5 V), run `motor_test_serial.ino` option 3.
2. Move ENABLE from GND to D8 and run `coil_winder.ino` as a dry run without wire.
3. Fix `claude/coil_winder_bom.md` (it still lists a Tr8x2 lead screw under "Still to buy").
## 2026-12-09 (third sync, from the Nov 24 – 30 build chat)

**Why this entry exists:** the earlier syncs today (commits 2b8fa9c and 90121a6) recorded the tube problems, the winder, the BOM and the winder bench results, but not the work from the build chat of Nov 24 – 30. No project doc changed after them; these items come from the chat. Details are in doc 06 §4d, doc 05 §9 and doc 09 items A.7–A.8.

### Changed since the evening sync
- **Build guide** (a Claude Doc with part pictures, 9 steps) written for the track, PVC supports and board; it leaves out the tube parts. Pipe stock (four pieces, about 240 in) and a cut plan, foot positions on the board in mm and inches, which printed parts are interchangeable, which piece each clip cap goes on (spiral rows derived, unverified), and the height of the first clip on the sp1 stack are in doc 06 §4d.
- **Measured travel time** from the funnel to the tube: 4.5 s (car centered) and 5.3 s (car rubbing the funnel wall), on bare PETG, no padding yet (doc 05 §9). The muzzle-speed numbers derived from these (about 1.5–1.8 m/s) are model estimates.
- **Tube dimensions** compiled from the CAD (doc 06 §4d); `spiral_18` STEP files and a private 3D viewer provided; `plate_9a_print_now.3mf` holds the two parts that do not depend on the tube (`spiral_02`, `sp2_cap1`).
- Print settings recorded: PETG, 4 walls, 7 % infill; filament estimate about 0.9 kg for plates 6–9 (guess).

### Built / printed so far
No change from the earlier Dec 9 entries: plates 2–4, `tray_wide_half` and plate 6 are printed; no record of plates 7–9 being printed; nothing built on the electronics side.

### Open issues
New: funnel wall friction and padding (A.7), and the unverified build-guide items (A.8). The tube joint, latch arms and transition (A.3) are still open.

### Next steps
1. Retime the car after any padding or wall smoothing.
2. Print `plate_9a_print_now.3mf` and plates 7–8 (test one foot fit first); decide the tube joint.
3. Follow the build guide on the first stack as a dry run.

Not compared in this entry: README key numbers (unchanged from the earlier syncs today). `track_v2.step` was not opened.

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
