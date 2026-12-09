# 09 – Open issues, assumptions and next steps

Status as of **Nov 20, 2026**, with items marked *Dec 9* added from the Nov 24 – Dec 7 project notes and items marked *Dec 9 (chat)* added from chat work between Nov 22 and Dec 8.

## A. Blocking issues

1. **P-channel MOSFET (Q1) not on hand.** The BOM assumed it came from the 3pdt kit, but that kit's only MOSFETs are N-channel (IRF540, IRFZ44). Buy an **IRF9540N** or any TO-220 P-FET ≥ 40 V with gate rating ≥ ±20 V. *History:* on Nov 19 Q1 was briefly redrawn as a **TIP127** PNP Darlington (which is in the kit), then reverted on Nov 20. If the TIP127 idea comes back: emitter to +30 V, collector to CHARGE_RAIL, same R12/R13 network (or 5.6 k base / 10 k base-emitter for ~5 mA drive), ~1–1.5 V drop, ~1 W (use a spare heatsink), and the maximum bank voltage drops from ~26 V to ~24.5 V.
2. **Car vs tube bore.** *Dec 9 update:* the owner said (Nov 25) the car is a Hot Wheels and cannot be changed, and that the printed v2 round tube works well. The narrower-printed-car plan is dropped unless the owner says otherwise (conflict C.10). Car data are in doc 06 §1. Earlier plan: a narrower car (~24-26 mm wide); alternative a ~34 mm flat-floored bore (would change the coil diameter and needs a new simulation).
3. **Tube joint, latch and transition.** *Dec 9 update:* redesigned in CAD on Nov 24-25 (doc 06 §4e): six-screw M3 flange joint, latch arms moved onto `spiral_18`, 70 mm transition. **Not printed and untested.** Open: print `spiral_18` plus the tube_A stub as a fit test (arm clearance is only 0.23 mm in CAD); board clearance at the joint (board top z not known, doc 06 §4e); roof feather edge at s = 92-97 mm; tube_A lip-down overhang; update plates 6 and 9, the saddle and strap after the owner approves. Coil spacing along the barrel is still not fixed. History: after plate 6 was printed (Nov 21) the old snap-tongue joint was loose, the old latch arms broke during support removal and the U-channel to round change was abrupt (doc 06 §4c).
4. **Coil stand** not designed (the tube saddle and strap exist in CAD; see doc 06 §4a).
5. **Firmware** not written (spec in doc 07).
6. **Coil winder** (*Dec 9*; [doc 11](11-coil-winder.md)): no record that anything mechanical is printed. Spindle motor turns; the traverse motor works with the module now in its slot, and the module that first failed (plastic around MS1-MS3 melted with an iron) is suspect and unreplaced (doc 11 bench log). `coil_winder.ino` has not been run on a real Nano. Verify the T8 nut hole spacing (16 mm circle assumed), LM8UU outside diameter (15 mm assumed), spool hole size, fit tolerances and A4988 Vref (0.64 V). Find 1 pushbutton if not in the kits.
7. **Funnel friction and padding** (*Nov 24*; doc 05 §9): the bare-PETG funnel wall costs about 0.8 s when the car rubs it (5.3 s vs 4.5 s). Options: sand or wax the walls, a slightly steeper floor, or rely on the beams to measure entry speed. Padding is not added yet and could slow the car; retime after adding it. What the timed runs covered is not confirmed.
8. **Build guide checks** (*Nov 24–30*; doc 06 §4d): the cap-to-spiral-piece mapping is derived and unverified; the visible difference of `sp1_cap1` from the other spiral caps is unknown; the old printed `spiral_18` as the bottom piece is unconfirmed; the assembly order is untried; foot positions are from CAD, not the real board.

## B. Instructor sign-off

The op amp / linear IC requirement is met by the **LM393 comparator + TL431 reference** charge cut-off (earlier designs used an LM358 comparator on the break-beam or on the bank). Confirm with the instructor that a comparator-based control loop counts. If not, a fallback discussed early on was an op amp gain stage on a sensor signal.

*Dec 9 (chat):* on Nov 30 the owner said they need a true op amp and that the LM393 is already soldered. There is no true op amp in the current design (LM393 comparator, TL431, LM317s, LM2596), and the Nano's ATmega328P has none (only an analog comparator on D6/D7 and a 10-bit ADC). Proposed in the chat, **not decided and not on any diagram**: add an LM358 (dual op amp, same pin numbers as the LM393) as a unity-gain buffer on the A0 bank divider, powered from the Nano's 5 V. Pin 3 = divider tap, pin 2 tied to pin 1, pin 1 = A0 (optionally via 1 kΩ), pin 8 = 5 V with 100 nF, pin 4 = ground; unused half: pin 5 to ground, pin 6 tied to pin 7. It also fixes a real issue: the 100 kΩ / 10 kΩ divider presents about 110 kΩ to the ADC (about 2.4 V at 26 V) against the recommended 10 kΩ or less. The LM358 input range at 5 V is about 0 to 3.5 V. This would need new holes on sheet 11, the netlist, the checklist and the BOM. Ask the instructor which kind of op amp circuit counts before adding it.

## C. Conflicts between documents (logged, not silently fixed)

1. **A0 divider ground:** the wiring guide §2 says dividers return on the logic-ground wire; §7 just says GND. Drawn to LOGIC_GND.
2. **TL431 TO-92 pinout:** verify against the datasheet of the actual part.
3. **Supply voltage:** "30 V" in the guide/BOM, "about 28 V" in the design summary. The 30 V figure is the current design; 28 V was the earlier plan.
4. **Max stored energy:** the safety note says 13.5 J (24 V). The maximum 27.5 V set point would store ~17.8 J (½ × 0.047 × 27.5²), though the charger can only reach ~26 V (~15.9 J) from 30 V. The diagram note rounded this to "about 16 J".
5. **20 A fuse in a 5×20 mm holder:** check the holder's current rating.
6. **Nano header order:** earlier diagram sheets drew the right-hand header column backwards (VIN at the USB end). Corrected Nov 22 (doc 03); verify against the labels on the owner's actual Nano.
7. **Spreadsheets** (`_mcu_v2`, Amazon order) are out of date relative to the 4-coil design.
8. **Winder lead screw** (*Dec 9*): `coil_winder_bom.md` (marked updated Dec 2) lists a Tr8x2 (2 mm lead) under "Still to buy", while the build packet and sketch use the 8 mm lead T8, listed as ordered. Resolved in the repo Dec 9 evening: the owner said in chat (Dec 2) that the 8 mm lead was the one bought. The project BOM file still needs fixing.
9. **Traverse driver module** (*Dec 9 evening*): the module that failed in the traverse position needs retesting in the spindle position or replacing; the owner's deadline for the winder was Thursday Dec 10 and the fallback is hand-guiding the wire while the spindle turns (doc 11).
10. **Narrower car vs Hot Wheels car** (*Dec 9*): docs 06 §1 and the Nov 24 handoff say the owner would print a narrower C7 Corvette-style car; in the Nov 24-25 chat the owner said the car is a Hot Wheels and cannot be changed. Not resolved: confirm which car is used.
11. **Board top height at the tube joint** (*Dec 9*): the design summary says z = -37 mm (about 8 mm under the new flange); doc 06 §4a says the tube is about 20 mm above the board near the saddle. Measure the board top at the joint.
12. **Capacitor count** (*Dec 9 (chat)*): the design uses 10 × 4700 µF; the owner has 20. All numbers in these docs are for 10. Arithmetic for 20 and the staged-charging hazard are in doc 03 §3; the simulator has not been re-run.

## D. Unverified assumptions

| Assumption | Value used | How to check |
|---|---|---|
| Spiral energy loss | 25 % (range 15–50 %) | Coils-off timing between beams |
| Coil force model | ±2–3× | Coils on vs off timing |
| Return path rolls at 5° | — | Roll test on printed pieces |
| Car mass | ~40 g with magnets | Weigh it (and the new printed car) |
| Magnet size | 8 × 5 mm N52 | Calipers on the assortment |
| Snap-latch fit / ~30 cycles / 1.1 % hook strain | CAD only | Print one pair |
| Crush-rib interference 0.17 mm/side | Guess | Press-fit one foot |
| Support positions on the board | CAD choice | Dry-fit on the real board |
| Receiver polarity | LOW = unbroken | Test sketch |
| H2D bed / plate sizes | From memory | Slicer |
| Perfboard layout (U6 and C11 moved Nov 22–23) | Script-checked for hole collisions only; nets not re-traced after the moves | Continuity check of every net before power |
| Perfboard letters (columns a–ae, rows a–z read from the back) | Owner's description; assumes the board is flipped left to right | Compare a few holes on the real board with sheet 13 |
| IR module wire colors and connector ends | Guide: emitter red/black, receiver red/black/white-yellow; header type depends on the ends | Look at the modules; test sketch |
| Capacitor can size | 18 mm × 25 mm as given by the owner; 7.5 mm lead spacing assumed | Calipers on the caps |
| Board size ~1340 × 490 mm | CAD extents + 25 mm | Dry-fit on the real board |

## E. Suggested next steps

1. Order the IRF9540N (and PVC, about 36 #6 self-tapping screws, and a wooden base about 1340 × 490 mm).
2. Print tube_A + tube_B (joint test), then `spiral_18` + tube_A (latch test); decide coil positions; design the coil stand.
3. Print the narrower car, check it in the tube and on the spiral.
4. Print one snap-latch pair and one PVC foot; then plates 6–8.
5. Wind and test coil 1 alone (resistance, single-pulse test).
6. Build the charger + comparator and run bring-up steps 1–2.
7. Write the beam/ADC monitor sketch, then the full firmware.
8. Measure coils-off speed and coil force; update the simulator; set the trip point.
9. Update the spreadsheets to the final design.
10. Get instructor sign-off on the comparator loop.
11. *Dec 9:* decide the tube joint and revise the parts; get a working second A4988 (or borrow one), set Vref and run `winder/motor_test_serial.ino` option 3; measure the T8 nut when it arrives, then print and test-fit the winder carriage before the other winder parts.
12. *Dec 9 (chat):* decide the op amp question with the instructor (doc 09 §B), decide whether to wire 10 or 20 caps and print the holder, and re-trace the perfboard nets near U6 and C11 before soldering.
