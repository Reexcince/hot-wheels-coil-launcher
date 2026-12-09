# 01 – Project history

This is the story of how the design got to where it is, compiled from every chat in the Claude project "Final Project". Dates are when each chat was last active (some chats ran over several days), so the order below follows the logic of the design rather than strict timestamps. Where a later chat corrected an earlier number, the correction is noted.

---

## Phase 1 – Choosing the project (chat: "Op amp magnetic levitation track")

**The brief.** The Linear Integrated Circuits final project must use an op amp in a circuit that can be built on a breadboard. The instructor's example was an op amp traffic light.

**Idea progression.**
1. Standard ideas were offered first: op amp traffic light (relaxation oscillator + integrator + three comparators), LDR night light with a Schmitt trigger, temperature alarm, LED bar-graph meter, function generator, active filters, instrumentation amplifier.
2. The owner wanted "something cooler/more advanced". Next round: **magnetic levitation with an analog PID controller**, Chua's chaos circuit, ECG monitor, analog computer, lock-in amplifier, analog synth, class-D amp, spectrum analyser.
3. The owner picked maglev and asked whether it could move a Hot Wheels car along a track. Answer: levitation and propulsion are separate problems; a PID maglev only holds one axis. The realistic option was wheels on the track with coils for propulsion (a linear motor).
4. **The owner's idea that became the project:** put a magnet on a Hot Wheels car, send it down a downward spiral, and near the bottom use a pulse of electricity to fling the car back up to the top of the track. This is a **coil launcher (coilgun) triggered by an op amp sensing circuit**, and it closes the loop so the car can run repeatedly.

**First architecture (analog).** Hall sensor (SS49E) near the bottom → op amp amplifier → comparator with hysteresis (Schmitt trigger) → op amp one-shot that sets the coil-on time → logic-level MOSFET → coil, with a flyback diode, powered from a capacitor bank kept to 12–24 V with a bleeder resistor.

**Early physics.** A 35 g car dropped 0.5 m has ~0.17 J. Breadboard coilguns are ~1–5 % efficient, so the coil can't lift the car from rest; the car must arrive with most of its energy already and the coil only tops it up. It can't be shot straight up, so a curved/inclined launch section is needed.

**Simulation and 3D printing.** A quick visual simulation was built to show the concept (coil strength 0 → car falls short; a 60 ms pulse is too weak; a 600 ms pulse stays on too long and pulls the car back). The same chat produced the first track CAD (spiral rail, funnel, feeder rail, stand) and a filament estimate: about 710–735 g of PLA for the track, funnel and stand; the 405 × 746 mm base plate to be cut from plywood/MDF instead of printed; PETG for the launch tube.

## Phase 2 – Parts lists and simplification

### Chat: "Wire gauge and parts kit"
- **16 AWG** silicone wire is right for the high-current loop (capacitor, MOSFET, coil, flyback diode); **18 AWG** would also work for short runs. Thin hookup wire is fine for signals. 5.08 mm screw terminals accept ~26–14 AWG.
- The Amazon order spreadsheet (`coil_launcher_amazon_order_updated.xlsx`) was updated to use the owner's kits: BOJACK resistor kit (lacks 82 k, 220 k, 36 k → use series pairs), BOJACK diode kit, breadboards, electrolytic kit, LED kit, transistor kit, 24 AWG hookup wire, zener kit. A ceramic capacitor assortment was still to buy.

### Chat: "Simplifying the EV charging parts list"
- The owner asked why it couldn't simply be *charger → sensor → microcontroller → timer → dump capacitor into coil*. Answer: that **is** the core of every coilgun, but the microcontroller can't switch tens of amps (needs a MOSFET), the coil's turn-off spike needs a **flyback diode**, the capacitor needs a **current-limited charger** and a **bleeder**, and the timing must cut the coil off before the magnet passes the centre.
- The owner wanted it to repeat automatically, and a microcontroller version needs fewer parts (~15 distinct items vs ~20). This produced the **microcontroller design** and `coil_launcher_shopping_list_mcu_v2.xlsx`:
  - Arduino Nano; **IR break-beam** pair instead of the Hall sensor (immune to the coil's magnetic field, no magnet needed for sensing).
  - **LM358 comparator with hysteresis** on the break-beam phototransistor as the op amp element; a trimmer sets the trip level for room light.
  - LM317 constant-current charger (1.25 V / 8.2 Ω ≈ 0.15 A) from ~28 V; buck module for 5 V logic; IRLZ44N driven through 100 Ω with a 10 k pull-down.
  - Bank divider changed to 47 k / 4.7 k because the kit had no 33 k; a 1N4733A 5.1 V zener suggested to protect the ADC pin.
- A flag was raised: the sheet assumed a **1.5 Ω coil (≈16 A peak)**, but 200 turns of 26 AWG on a 40 mm tube is ~26 m ≈ **3.5 Ω (≈7 A)**. To be measured once wound.

## Phase 3 – Circuit simulation and coils

### Chat: "Arduino Nano circuit simulation"
- A block wiring diagram for the microcontroller version: 28 V supply → fuse → LM317 CC → 1N4007 → capacitor → coil/MOSFET; Nano reading the bank via a divider on A0; break-beam via LM358 into D2; READY LED; gate on D3.
- Falstad CircuitJS was explored. It turned out Falstad's **AVR8js** demos can run real Arduino sketches alongside a circuit. The owner built the circuit with the gate on `pin 3`; the first pulse landed at t = 1.3 s instead of the predicted 1.0 s (either a start offset or clock scaling, not resolved).
- A list was made of everything on the real build that the simulation doesn't model (real charger, buck, IR beam hardware, READY LED, bleeder, gate pull-down, the mechanical parts).

### Chat: "Coils information lookup"
- Summary of the coil so far: ~200 turns of 26 AWG, ~27 m, ~2.5 mH, Kapton between layers, 1N5408 flyback, IRLZ44N.
- **Correction:** the pulse should be ~8–10 ms, not the earlier ~250 ms (which came from the slowed-down simulation). At ~2 m/s the car crosses a 30 mm coil in ~15 ms.
- **First-principles force estimate:** ~0.4 N on one 8 mm magnet with 26 AWG, ~1 N with 22 AWG → only ~5–10 mJ added per stage, against ~22 mJ minimum and ~70 mJ wanted. **One coil probably isn't enough.** Levers in order: more coil stages, stacked magnets, 22 AWG wire, coil closer to the magnet.

### Chat: "Project chat search" (track)
- The real car measured **1.25 in wide × 0.75 in tall (31.8 × 19.1 mm)**, smaller than the assumed 34 × 26 mm. Suggested a narrower rail and smaller tube.
- Speed at the coil from a 0.22 m drop with 25 % loss: ~1.8 m/s, ~47 mJ of kinetic energy, so a coil adding 5–8 mJ is only a 10–17 % top-up.

### Chat: "Hot Wheels"
- A phone 3D scan of a Red Bull F1 toy car (OBJ + textures + USDZ) was repaired into a closed, watertight solid (4,000- and 2,500-triangle STL, ~78.7 × 29.4 × 15.5 mm) so it could be imported and knitted in SolidWorks.

## Phase 4 – The four-stage design (chat: "Parts list origin" and the simulator)

- The origin of the parts list was traced (analog sheet → simplification → `_mcu_v2`).
- An **interactive launch simulator** was built (https://claude.ai/artifact/GfMrSTq9BscxwHRyj3t1sx). It models the car rolling from rest at the top of the spiral, a spiral energy loss (25 % assumed, adjustable), gravity and rolling friction (0.02) up the inclined barrel, and the force of each coil from the capacitor discharge.
- Result: **4 coils, 3 stacked N52 8 × 5 mm magnets, 200 turns of 22 AWG, 20 mm wide, wound directly on a 44 mm OD tube, all 10 × 4700 µF caps at 24 V.** Coils sit 32 mm apart centre to centre; the four use ~404 ft of the 505 ft spool. Fewer coils/magnets fall short (3 coils + 2 magnets: ~6 mm clearance; 1 coil + 1 magnet: ~187 mm short).
- The simulator derives entry speed from drop height (≈465 mm in that version) rather than typing it in.
- Design summary saved to the project: `coil_launcher_design_summary.md` (copied into docs 05 and 06 here).

## Phase 5 – Mechanical parts for printing

### Chat: "Spool with detachable drill adapter"
- A **coil-winding jig** that spins the printed launch tube on a cordless drill: drive plug, detachable 9 mm hex drill adapter, tail plug, tail cradle, two flanges with set screws, and a 20 mm gap clip. Laid out on one plate for a **Bambu Lab H2D** (0.4 mm nozzle) and delivered as a ready-to-slice Bambu Studio 3MF with per-part settings.
- Discussion of replacing glue with screws: screws for everything structural; keep glue or tape for the car's magnets and the landing-tray felt.

### Chat: "Spiral drop for 3D print test"
- A **90° test section** of the spiral to check the car rolls and holds the curve. After the owner gave the car size (32 × 80 × 15 mm), it became 46 mm wide inside, 12 mm walls, R = 120 mm, 8° slope; delivered as STL, STEP for SolidWorks, a print-oriented 3MF, and the build123d Python script that generates it.

### Chat: "Spiral drop track design" (longest chat, still active)
- Started from the corrected charger numbers (see below).
- Built the full **track_v3**: spiral R = 120 mm, 1.5 turns at **18.5°** (owner wanted it steeper), 5° return path (tray → 180° U-turn → feeder back to the spiral top), funnel/tray placed exactly 305 mm across and 305 mm up from the muzzle.
- Split into **29 track pieces + 2 tube parts** with glue-free **side-release snap-latches**, nested onto print plates.
- **Landing window analysis** that accounted for the car's length (old point-mass figures were wrong).
- Supports went through three designs: printed columns/posts (no base, flimsy, bar could slide off; owner's 2-wall 5 %-infill prints split between layers) → stacked-segment "v4" system → final **½ in Schedule 40 PVC pipe with printed feet and clip caps**.
- A bug was fixed in `tray_neck_half` (its straight start sloped the wrong way).
- Most recent: tube_A has no latch to the bottom spiral piece (`spiral_18`), so `spiral_18` will be reprinted with latch sockets; a round 40 mm bore may not fit a 32 mm-wide car flat, so the owner plans to 3D print a narrower car (~24–26 mm wide, C7 Corvette style) and keep the coil design. Tube, `spiral_18` reprint and supports were being redrawn and added to plates.

## Phase 6 – Power electronics detail

### Chat: "Track launch power calculation"
- Checked the Amazon wishlist: 26 items, **$379.71** before tax/shipping. Flagged missing epoxy, missing heatsinks, a probable duplicate 16 AWG order. Owner chose a **10-pack of TO-220 screw-on heatsinks**; they are fine because LM317 heating is bursty, with a silicone pad and insulating washer since the tab is live.
- Produced `power_bank_bom.md` (doc 04).

### Chat: "Capacitor energy storage design"
- The owner asked how to store **100 J and release it in 1 ms**. Answer: that's 100 kW, needs a high-voltage (200–450 V+) pulse capacitor bank with an SCR/IGBT and milliohm wiring. At this project's 24–30 V it would take thousands of amps and a few-turn coil; the existing 200-turn coil can only absorb ~1 J in 1 ms. **Conclusion: not needed** — the shot needs only ~0.1–0.2 J of coil work and the 13.5 J bank is already enough.

### Charger correction
- Two LM317s at 8.2 Ω give 0.152 A **each**, i.e. **0.3 A total, not 0.6 A**. Fix adopted: **four LM317s** (0.6 A). Peak dissipation is ~4.2 W per regulator.

### Chat: "Coil launcher wiring diagram"
- `wiring_guide.md` (doc 03) was turned into an **8-sheet printable wiring diagram**: overview, charger, cut-off, bank, coil stage, Nano + beams, star ground, pinouts + safety + bring-up. Reference designators were assigned (F1/F2, Q1–Q6, U1–U8, D1–D5, R1–R33, RV1, C1–C15).
- Found that the **P-channel MOSFET (Q1) is not in the 3pdt transistor kit** (its MOSFETs are IRF540 and IRFZ44, both N-channel). On Nov 19 Q1 was briefly redrawn as a TIP127 PNP Darlington (which is in the kit); on Nov 20 it was reverted to the **IRF9540N**, which must be bought.
- Other conflicts were logged rather than silently fixed (see doc 09).

## Phase 7 – Documentation, tube redesign and build planning (Nov 20–23, 2026)

- **Nov 20:** The GitHub repo and this documentation were created. The launch tube, spiral end and tube stand were redesigned in CAD (doc 06 §4a); nothing from that redesign is printed yet.
- **Nov 21:** A daily scheduled task was created to update this repo each morning. The owner noted ideas for the car (3D-printed wheels, small polished metal rod such as a nail for axles, Nyoil lubricant); nothing was designed and nail diameter is not decided. Q1 and R12 were moved to the breadboard in the wiring diagram (doc 03).
- **Nov 22:** The wiring diagram grew to 12 sheets (breadboard split, "no breadboard" list, perfboard plan and nets). The owner reported VIN is not beside the USB connector; the Nano header order was corrected on every affected sheet (doc 03). The perfboard was confirmed as 26 × 31 holes. Wooden base estimate (~1340 × 490 mm) and screw count (~36 × #6 self-tapping) were worked out (doc 06 §4b).
- **Nov 23:** A sheet 13 back (solder-side) view and an interactive build checklist (85 wires, 42 parts, front/back toggle) were added; U6 was moved one hole toward the Nano.
- **Nov 24:** The scheduled run on this date could not reach the repo (access not enabled for the session). The repo was updated manually in a chat instead; see [PROGRESS.md](PROGRESS.md).

## Phase 8 - Tube v3 and hand-winding spindle (Nov 24-27, 2026)

- **Nov 24-25 (tube chat):** read the plate 6 problems, then redesigned the tube joint, the track-to-tube transition and the latch (doc 06 §4e). The owner chose a six-screw M3 flange joint (after ordering stainless M3 nuts), a 70 mm transition and latch option B (arms moved onto `spiral_18`). The owner stated the car is a Hot Wheels that cannot be changed and that the printed v2 round tube works well, so the tube dimensions stayed. tube_A, tube_B and the reworked `spiral_18` were built in CAD and exported as STEP and 3MF on Nov 25 (not printed).
- **Nov 26:** a printed drum spindle for hand-winding the coils was designed in an interactive back-and-forth (doc 06 §5b); STEP and 3MF files made on request.
- **Nov 27:** the owner reported the spindle assembled and asked how to start winding; start-lead hole turned out too small to see after printing (drill it out).

## Phase 9 – Perfboard letters, capacitors and the op amp question (Nov 30 – Dec 8, 2026)

- **Nov 30:** The owner asked which op amp the design uses and said the LM393 is already soldered and a true op amp is needed for the class. The answer: there is no true op amp (the LM393 is a comparator, and the Nano has none). An LM358 buffer on the A0 divider was proposed, not decided (doc 09 §B).
- **Dec 2–3:** A 3D-printable holder for the capacitors was designed (doc 06 §4f). The owner has 20 caps (18 mm × 25 mm cans), so the energy, charge time and bleeder arithmetic for 20 was worked out, the hazard of joining an empty bank to a charged one was explained, and it was confirmed that the caps go in parallel and that all four coils share one bank (doc 03 §3).
- **Dec 8:** The owner's perfboard is lettered, not numbered; all perfboard sheets and the checklist were relabelled with letters on all four edges (doc 03). The checklist gained zoom and opens on the back view. IR emitter and receiver headers, hole by hole, and the advice to use all five beams were added. An error was found in a chat reply (U6 and C11 holes quoted wrongly); the diagram itself was right and the correct holes are in doc 03.
