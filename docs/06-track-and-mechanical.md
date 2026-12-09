# 06 – Track and mechanical design

Sources: `coil_launcher_design_summary.md` and the chats "Op amp magnetic levitation track", "Spiral drop for 3D print test", "Spool with detachable drill adapter", "Hot Wheels" and "Spiral drop track design". CAD was generated in Python (build123d for STEP solids, trimesh for meshes and plate layouts) and delivered as STEP, STL and 3MF files in those chats. **All geometry is checked in CAD only unless marked printed**; fit, snap force and strength are untested.

Printer: **Bambu Lab H2D**, 0.4 mm nozzle (plates laid out for the 260 × 280 mm both-nozzle zone with 20 mm margins in the latest plates; earlier plates used 325 × 320 and the full 350 × 320 bed).

---

## 1. The car

- Measured: **32 mm wide, 80 mm long, 15 mm tall**, about **40 g** with magnets (bare car ~27 g). (An earlier measurement of a different car was 31.8 × 19.1 mm.)
- Magnets: 3 stacked N52 discs, 8 × 5 mm, mounted low with poles along the direction of travel, on the side nearest the tube wall. Glue or tape them on (screws aren't practical on a die-cast car).
- **Planned change:** the round 40 mm tube bore may not let a 32 mm-wide car sit flat (its lower corners would ride up the curved wall). The owner plans to **3D print a narrower car** (C7 Corvette-style body scaled to ~24–26 mm wide, ≤ 20–22 mm tall, 60–80 mm long) so the coil design and 40 mm bore can stay. A C7 scaled to ~24 mm wide is roughly 58 × 24 × 16 mm.
- A separate chat repaired a phone 3D scan of a Red Bull F1 toy car into a watertight 78.7 × 29.4 × 15.5 mm STL for SolidWorks.

## 2. Track geometry (track_v3)

| Feature | Value |
|---|---|
| Channel | 46 mm wide inside, 3 mm walls and floor, 12 mm wall height (≈ 4 mm slack each side for an 80 mm car on R 120) |
| Spiral | Centreline radius 120 mm, 1.5 turns at **18.5°** (made steeper at the owner's request; the original test section was 8°) |
| Return path | Landing tray → 180° U-turn → feeder rail back to the spiral top, all at **5°** (a guess at the shallowest slope that still rolls) |
| Landing tray / funnel | Open front edge exactly 305 mm across and 305 mm up from the muzzle; floor slopes 5°; narrows to the 46 mm chute |
| Launch tube | 65°, 176 mm straight; 44 mm OD / 40 mm ID; muzzle at about x 266, z 221 mm in the CAD frame |

**Why 46 mm?** An 80 mm-long car on a 120 mm radius sweeps about 38 mm of width; the first 40 mm test track left only 2 mm. If the car rubs, the fix is a larger radius (e.g. 150 mm) at the cost of footprint.

### The spiral test section (first print)
A 90° quarter-turn at R = 120 mm, 8° slope, 46 mm wide, 12 mm walls: about 146 × 146 × 41 mm, ~43 cm³. Delivered as STL, STEP (for SolidWorks, not parametric — edit the parameters at the top of `spiral_step.py` and re-export), print-oriented STL/3MF (149 × 149 × 20.5 mm). Test: roll the car with and without magnets; check it stays off the outer wall, doesn't slide or tumble, and time the exit speed.

## 3. Print split and snap-latch joints

- **29 track pieces + 2 tube parts:** 18 spiral sectors (`spiral_01`…`spiral_18`), 3 feeder pieces, 6 U-turn pieces, 2 tray halves (`tray_neck_half`, `tray_wide_half`), plus `tube_A` and `tube_B`.
- **Joints: glue-free side-release snap-latches.** The high (uphill) end of each piece is **male**: two hook arms with barbs plus a floor tongue. The low end is **female**: two catch pockets plus a floor recess. Pry the pockets open to detach. Designed for roughly 30 assemble/disassemble cycles.
- **Material: PETG.** PLA hooks are likely to snap. Hook strain estimate about 1.1 % (guess).
- Checked in CAD: all 28 latched joints show zero overlap between mating pieces. Print one pair first to test fit and snap force.
- **Not yet latched:** spiral → tube and tube_A → tube_B. `spiral_18` (bottom spiral piece) has plain walls at its low end; it will be **reprinted with latch sockets** so tube_A can latch to it.
- **Bug fixed Nov 20:** the 30 mm straight start of `tray_neck_half` sloped the wrong way (5 mm step). The fixed STL is in the new plates.

### Print status (Nov 20, 2026)

| Status | Parts |
|---|---|
| **Printed** | Plates 2–4 (feeder, spiral, U-turn, tube_A) and `tray_wide_half` |
| Not printed | `spiral_02`, `tray_neck_half`, `tube_B` (on new plates 6–8), support pieces |
| Redesigned in CAD, not printed | tube_A / tube_B (snap collar), `spiral_18` reprint with latch sockets, tube saddle + strap (see §4a; plates 6 and 9) |
| Not designed | Coil stand, coil positions along the barrel |

Print notes: running surface face-down on a smooth bed at 0.2 mm layers; no supports on the running surface; at least 3 walls.

## 4. Support system: ½ in PVC pipe + printed connectors

Final design (Nov 20, CAD only, plates 6–8 ready, not printed). It replaces two earlier designs:
1. **Printed columns/posts/bars** — no base, flimsy stacked joints, the bar could slide off the track. The owner's prints at 2 walls / 5 % infill broke with a clean split between layers (tall upright prints are weak across layers).
2. **Stacked-segment "v4" system** — round foot + square 36 mm segments with an inside square peg/socket and outside snap-latch arms, clip caps on top. About 7.2 L of solid; obsolete.

**Current design**
- **Column:** ½ in Schedule 40 PVC (OD 0.84 in = 21.34 mm), standing on a board (owner supplies the board and its fasteners).
- **Printed foot:** 90 mm round plate 6 mm thick, 36 mm square collar 45 mm tall, 22.2 mm bore 42 mm deep with 3 crush ribs (~0.17 mm interference per side, a guess — test one), 2 × 3.0 mm pilot holes for the pipe screws, 2 gussets, 4 optional board-screw holes.
- **Printed clip cap:** a snap-on clip whose prongs hook over the track wall tops (so the track can't slide sideways or lift), on a 36 mm block with the same bore and 2 pilot holes. Blind bore on the top cap of a stack; through bore on lower caps so the pipe passes through. The lowest spiral support (clip at z 10.5 mm) is one piece, foot + cap.
- **Screws:** #6 × ½ in pan-head self-tapping, 2 per printed part (~34 total). (Screwing into printed plastic was dropped; the owner's M3 screws are flat-tipped.)

**Layout** (8 stacks; positions chosen in CAD, not confirmed on the real board)

| Stack | Position | Pipe length (mm) |
|---|---|---|
| Spiral 15° | outside, radius 175, carries a 2nd clip one turn up | 275 |
| Spiral 105° | outside, radius 175, 2nd clip one turn up | 338 |
| Spiral 195° | outside, radius 175 | 149 |
| Spiral 285° | outside, radius 175 | 212 |
| Feeder | x = 250 | 413 |
| Feeder | x = 650 | 448 |
| U-turn | 135° | 496 |
| Tray | near the wide end, x ≈ 642 | 530 |

Total ≈ 2.9 m (buy two 10 ft sticks). Lengths are from the bottom of the foot bore (z −28) with the foot on the board top (z −37). Foot positions are in `pvc_pipe_cut_list.csv`.

- Checked in CAD: zero overlap with every track piece, tube piece and other stack. Not checked: crush-rib fit, screw hold in PVC, sag between supports (hand estimate small; latch joint play is the bigger unknown).
- Printing: plates 6–8 hold the 3 unprinted track parts plus 17 support pieces (7 feet, 1 foot+cap, 9 caps). Caps lie on their side, feet upright, foot+cap upright with supports under its arm. PETG, ~4 walls, 15–20 % infill. ~1.2 L solid, ~0.7–0.9 kg filament (guess).
- **Board footprint** about 1340 × 490 mm (CAD extents + 25 mm margin; guess).
- **Tube stand:** now designed, see §4a. **Coil stand:** not designed yet.

### 4a. Launch tube, spiral end and tube stand redesign (Nov 20, 2026; CAD only, not printed)

Replaces the old butt-jointed tube_A / tube_B and the old `spiral_18`. Source: project note `tube_redesign_note.md`. Plates: plate 6 (changed) and plate 9 (new); plates 7 and 8 (PVC supports) unchanged.

**Why:** nothing held the tube (two plain butt joints, no latch, no stand), and `spiral_18` had no female latch at its low end because no piece was designed to latch onto it. The tube bore is unchanged (44 mm OD, 40 mm ID, round); the owner will print a car that fits it (rough check: about 24–26 mm wide, 20–22 mm tall, untested).

| Part | What it is |
|---|---|
| `spiral_18` (reprint) | Same as before, plus the track's female latch pockets at its low end |
| `tube_A` | 30 mm U-channel stub (track cross-section) with the track's male latch, then the round tube. Muzzle position is unchanged: the stub replaces the first 30 mm of the old 60 mm straight |
| `tube_B` | Collar sleeve (OD 52, bore 44.4, 28 mm long, swept along the tube's 110 mm radius arc) over the end of tube_A. Two snap tongues (2.4 mm thick, ~20 mm long, 10 mm wide, 0.9 mm inward bumps) drop into two 1 mm pockets in tube_A's outer wall. Tongue strain ~1 % (guess) |
| `tube_saddle` + `tube_strap` | Printed clamp around tube_B 18–42 mm past the joint (the tube is only ~20 mm above the board there, so no PVC pipe). Strap held by two #6 self-tapping screws into 3.0 mm pilot holes; the saddle base has four board-screw holes |

- No muzzle stand. Hand estimate: the tube itself is stiff; the main wobble source is play in the tube_A / tube_B joint (~0.4°, a guess, about 1–3 mm at the muzzle). Add a clamp later if it wobbles.
- The 176 mm straight barrel is bare, so coils can go anywhere on it (**coil positions not decided yet**).
- **Plate 6:** `tray_neck_half`, `sp0_cap2`, `sp1_cap1`, `tube_A`, `tube_B`, `tube_saddle`, `tube_strap` (tallest: tube_B, ~282 mm). **Plate 9:** `spiral_02`, `spiral_18`, `sp2_cap1`.
- Checked in CAD: zero overlap between the new parts, the other track pieces and each other (the `sp0` clip touches `spiral_18` by design, ~0.1 mm; the saddle is ~5 mm from the `sp3` foot). **Not tested:** snap force, tongue flex life, saddle strap grip, car fit.
- Printing: tubes print upright, leaning ~28°, so expect small supports at the collar end; the tongues and latch arms flex across layers in that orientation (weaker). First prints: tube_A and tube_B together to test the joint, then `spiral_18` with tube_A to test the latch.

### 4b. Board and screws (Nov 22, 2026)

- **Wooden base:** about **1340 × 490 mm** (53 × 19.3 in), from CAD extents of the track, supports and tube plus 25 mm margin on every side. An estimate, not checked against the real layout. A 4 × 2 ft sheet is too short; plan on about 5 ft × 20 in. It does not include space for electronics, coils or the capacitor bank.
- **Screws:** #6 × ½ in pan-head self-tapping for the PVC feet and caps (about 34) plus 2 for the tube strap, about **36 total**; buy a few spares. Board screws for the feet and saddle are the owner's choice (the holes are #6 clearance, 4.2 mm, counterbored).

### 4c. Problems found after printing plate 6 (Nov 21; from the Nov 24 tube handoff)

Plate 6 was printed Nov 21 and showed three problems with the §4a tube design:

1. The `tube_A` / `tube_B` snap-tongue joint is **loose and wobbly**. Redesign needed.
2. The `tube_A` track-end male latch arms **broke off when the supports were removed**. Plan: make them stronger, change the print orientation, and use a support gap of 0.3 mm or more.
3. The change from U-channel to round tube is **abrupt**. Plan: add a 60–80 mm taper so the car does not hit the edges.

Decisions so far: tube stays round, 44 mm OD / 40 mm ID. The owner is modelling a C7 Corvette car to fit. Rejected joints: printed M3 thread screws and a bayonet ring. Joint options still open: hose-clamp V-band flange, four printed M6 bolts and nuts (flange about 76 mm OD), coarse union nut, heat-set M3 inserts; alignment lip about 2 mm with a 0.2 mm gap. `spiral_18` (plate 9) is on hold until the latch arms are final; `spiral_02` and `sp2_cap1` are cleared to print. The tube saddle and strap move about 15 mm if the flange grows. Printing: Bambu H2D, PETG, 4 walls, 7 % infill, no glue, about 30 disassemblies, minimal supports.

Print status caveat: the Nov 24 doc 06 and progress log list the old `tube_A` as printed and superseded; the tube handoff implies plate 6 was printed as a whole. The project notes do not say which plate 6 parts were printed, so check the printed parts against the plate list.

## 5. Coil-winding jig ("spool with detachable drill adapter")

Winds each coil directly onto the printed launch tube while a cordless drill spins the tube. An automatic winder (Nano + 2 steppers) was designed later; see [doc 11](11-coil-winder.md).

| Part | Description |
|---|---|
| 1. Drive plug | 39.6 mm plug into the tube's 40 mm bore (snug slip fit), 62 mm collar, pocket with four M3 holes |
| 2. Drill adapter | Detachable; bolts to the drive plug with four M3 screws; 9 mm across-flats hex shank, 35 mm long (fits chucks opening to ~10 mm) |
| 3. Tail plug | Fits the other tube end, 8 mm pin |
| 4. Tail cradle | 8.8 mm hole for the tail pin; screw to the bench (two 4.4 mm holes for M4) or clamp |
| 5. Flange ×2 | 72 mm end walls (coil OD ~67 mm at 8 layers), two M3 set screws each |
| 6. Gap clip | Sets the 20 mm flange spacing; snap on, tighten flanges, pull off sideways before winding |

- All seven parts on one H2D plate; delivered as `coil_jig_plate.3mf` / `.stl` and a ready-to-slice Bambu Studio 3MF with per-part settings (PETG, 5 walls, 0.2 mm layers, 100 % infill on the adapter, supports under the drive plug's collar).
- Fasteners: only screws (M3 for the adapter and set screws; M4 or a clamp for the cradle). Wax the tail pin lightly.
- Estimates to test-fit first: 0.4 mm plug clearance, 2.5 mm M3 tap holes, clip flex. Run the drill slowly.

**Winding procedure:** 8 layers × 28 turns of 22 AWG, Kapton tape between layers, ~30.8 m per coil. Wind one coil at a time. Sand the enamel off the lead ends (400 grit) before soldering. Build and test coil 1 alone before winding the rest.

## 6. Earlier track/stand concept (superseded)

The first track model (chat "Op amp magnetic levitation track") had a spiral rail, funnel, feeder rail and a printed stand on a 405 × 746 × 8 mm base plate (cut from plywood/MDF). Filament estimate ~710–735 g PLA plus ~120–150 g PETG for the tube. `track_v2.step` in the Claude project is the intermediate full-track model; track_v3 (above) replaces it.
