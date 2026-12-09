# 04 – Bill of materials

Source: `power_bank_bom.md` (updated Nov 16, 2026: Amazon wishlist plus three added kits), corrected with the later finding that the P-channel MOSFET is **not** in the kit. Reference designators match [doc 03](03-electronics.md).

**Kits referred to below**
- **3pdt kit:** "Power Transistor, Mosfet, Thyristor and Voltage Regulator Assortment Kit, 82 pcs, 24 Types" — contains TIP122, TIP127, TL431A, LM317, IRF540, IRFZ44 (no P-channel MOSFET).
- **BOJACK diode kit** (14 values, includes 1N5408 and 1N5822).
- **BOJACK resistor kit**, 1000 pcs, 25 values, 5 %, ¼ W: 1, 2.2, 3.3, 10, 22, 47, 68, 100, 120, 150, 220, 330, 470, 560, 680 Ω; 1 k, 2 k, 2.2 k, 4.7 k, 5.6 k, 10 k, 22 k, 47 k, 100 k, 1 M.
- **BOJACK IC kit** (LM393), **ALLECIN** ceramic capacitor kit, **QBGTFAK** fuse kit, **EDGELEC** 8.2 Ω resistors, **Chanzon** LM317T 10-pack, **Cermant** 4700 µF 10-pack.

## ⚠ Still to buy

| Qty | Part | Notes |
|---|---|---|
| 1 | **P-channel MOSFET (Q1)**: IRF9540N or equivalent | TO-220, ≥ 40 V, gate rating ≥ ±20 V (gate is driven to about −15 V). 0.6 A, no heatsink needed. Not in the 3pdt kit. |
| 2 | 10 ft sticks of ½ in Schedule 40 PVC pipe | For the support stacks (~2.9 m needed) |
| ~34 | #6 × ½ in pan-head self-tapping screws | PVC-to-printed-part, 2 per printed support part |
| 1 | Base board + fasteners | ~1340 × 490 mm footprint (estimate) |

Capacitors: the owner said on Dec 2 that they have 20 × 4700 µF (the design uses 10; see doc 03 §3). The owner gave the can size as 18 mm diameter × 25 mm high (not independently checked; lead spacing 7.5 mm is assumed). A printed holder for them is in `cad/` (doc 06 §4f).

Also confirm on arrival: the diode kit has at least 4 × 1N5408; the magnet assortment has 8 × 5 mm discs (need 3); the 5×20 mm fuse holder is rated for 20 A.

## Bank and charger

| Qty | Ref | Part | Rating | Purpose | Source |
|---|---|---|---|---|---|
| 10 | C1–C10 | 4700 µF electrolytic | 35 V | Energy bank (47 mF) | Cermant 10 pcs |
| 1 | — | DC bench power supply | 30 V 10 A | Charger input; its output button is the power switch | HANGELL 30 V 10 A |
| 4 | U1–U4 | LM317T | TO-220 | Constant-current chargers, 0.152 A each | Chanzon 10 pcs |
| 4 | R1–R4 | 8.2 Ω resistor | 1 %, ½ W (dissipates 0.19 W) | Sets charge current | EDGELEC 100 pcs |
| 4 | — | TO-220 heatsink | screw-on fin | LM317 cooling | 10-pack heatsinks |
| 4 | — | Silicone pad + insulating washer | — | LM317 tab is the output, must be insulated | Spares from the IRLZ44N kit |
| 1 | D1 | 1N5822 Schottky | 40 V, 3 A | Stops the bank back-feeding the LM317s | Diode kit |
| 5 | R14–R18 | 10 k resistor | ¼ W | Bleeder (2 k total, 0.06 W each at 24 V) | Resistor kit |
| 2 | F1, F2 | 5×20 mm fuse + holder | 1 A (supply), 15–20 A (bank to coils) | Protection | QBGTFAK kit |

## Charge cut-off

| Qty | Ref | Part | Purpose | Source |
|---|---|---|---|---|
| 1 | U5 | LM393 dual comparator (powered from 30 V; unused half tied off) | Compares divided bank voltage with 2.5 V | BOJACK IC kit |
| 1 | U6 | TL431 (cathode tied to ref) + 10 k bias from 30 V | 2.5 V reference | 3pdt kit + resistor kit |
| 1 each | — | 100 k (top); 10 k fixed + 10 k 10-turn pot RV1 (bottom) | Bank divider to − input; trip 15–27.5 V | Resistor kit + 3590S pot |
| 1 each | — | 1 k (TL431 to + input), 1 M (output to + input) | ~0.3 V hysteresis at the bank | Resistor kit |
| 2 | — | 10 k (output pull-up to 30 V, base resistor) | Comparator output | Resistor kit |
| 1 | Q2 | TIP122 NPN Darlington | Pulls the P-FET gate down | 3pdt kit |
| 1 | Q1 | P-channel MOSFET ≥ 40 V (IRF9540N) | High-side switch for the LM317 inputs | **Buy separately** |
| 2 | — | 10 k (gate to source, gate to TIP122 collector) | Sets Vgs ≈ −15 V | Resistor kit |
| 2 | — | 100 nF ceramic | Decoupling / filtering | ALLECIN kit |

## Coil stages (×4) and control

| Qty | Ref | Part | Source |
|---|---|---|---|
| 4 | Q3–Q6 | IRLZ44N logic-level MOSFET | On hand (kit with mounting hardware) |
| 4 | — | TO-220 heatsinks for the MOSFETs | Remaining fins from the 10-pack |
| 4 | D2–D5 | 1N5408 flyback diode (3 A, ~200 A surge) | Diode kit |
| 4 | R19–R22 | 100 Ω gate resistor | Resistor kit |
| 4 | R23–R26 | 10 k gate pull-down | Resistor kit |
| 4–5 | — | IR break-beam emitter/receiver pairs | On hand (5 pairs) |
| 5 | R27–R31 | 10 k beam pull-ups | Resistor kit |
| 1 | R32/R33 | 100 k / 10 k A0 divider + 100 nF | Resistor kit + ceramic kit |
| 1 | U8 | Arduino Nano | On hand |
| 1 | U7 | LM2596 buck module (set to 7.0 V) | On hand |
| 1 | — | 10 µF + 100 nF at the Nano 5 V pin | Kits |
| ~404 ft | — | 22 AWG enamelled magnet wire (505 ft spool) | On hand |
| 3 | — | N52 neodymium discs, 8 mm × 5 mm | Magnet assortment (confirm size) |

## Coil winder (optional; see [doc 11](11-coil-winder.md))

Source: `coil_winder_bom.md` and `coil_winder_build.md`, updated Dec 2, 2026. Estimated cost for the bought and ordered parts: about $33–45.

| Qty | Part | Status |
|---|---|---|
| 1 | **T8 lead screw, 8 mm lead (4 starts), 150 mm, with brass flange nut** | **Bought Dec 2** (the owner confirmed in chat that the 8 mm lead was the one bought), not arrived as of the Dec 2 note. The sketch uses `LEAD_MM = 8.0`. Check that the 4 flange holes are on a 16 mm circle (assumed). |
| 2 | NEMA17 pancake stepper, 1.0 A, 13 N·cm, 5 mm D-shaft | Bought |
| 1 | A4988 3-pack with heatsinks (sense resistors R100, Vref 0.64 V) | Bought |
| 1 | Coupler 5 mm to 8 mm, 20 × 25 mm (2-pack) | Bought |
| 1 | 8 mm × 150 mm rods (2-pack); LM8UU bearings (10-pack) | Bought |
| 16 | M3 steel nuts | Ordered Nov 25 (count them) |
| 1 | Pushbutton | Still to find (may be in the kits) |

**Update Dec 9 (evening):** the owner said in chat on Dec 2 that the 8 mm lead T8 was the one bought, which settles the conflict below in favor of the build packet; `claude/coil_winder_bom.md` in the project still needs that line fixed. A replacement A4988 may also be needed (one module failed, see doc 11 bench log).

\1 `coil_winder_bom.md` (marked updated Dec 2) still lists a Tr8x2 lead screw (2 mm lead, 1 start) under "Still to buy", while the build packet and sketch use the 8 mm lead T8 as ordered. This repo follows the build packet and sketch; the project BOM file has not been corrected. Confirm which screw was actually ordered. Tr8x2 would need `LEAD_MM = 2.0` (and a different `BACKLASH_STEPS`).

## Tube joint and hand-winding spindle hardware (Nov 25-26)

| Qty | Part | Notes |
|---|---|---|
| 6 + 6 | M3×16 socket-head screws + stainless M3 hex nuts | Tube_A / tube_B flange joint (doc 06 §4e). From the owner's 1120-piece M3 screw assortment (M3×6/8/10/12/16/20/25/30) and 300-piece 304 stainless M3 nut set (5.5 AF × 2.4 mm assumed; measure). |
| 6 | M3×30 screws | Drum spindle loose cheek (doc 06 §5b) |
| 4 | M3×10 screws | Drum spindle shank flange |
| 10 | Stainless M3 hex nuts | Drum spindle nut pockets |

## Wiring and build supplies

- 16 AWG silicone wire (bank bus and coil loops); 24 AWG stranded hookup wire (everything else).
- Screw terminals (5.08 mm), perfboard, heat shrink, breadboard and jumpers for the logic.
- Kapton tape between coil layers; 400-grit sandpaper to strip enamel at the coil leads.
- M3 screws (coil jig), CA glue or tape for magnets on the car, felt for the landing tray.
- PETG filament (track, latches, tube, supports; PLA latch hooks are likely to snap).
- Tools: multimeter, soldering iron and tip cleaner, calipers, mini electric screwdriver, safety glasses.

## Cost

The Amazon wishlist at the time of the check (chat "Track launch power calculation") had 26 items totalling **$379.71** before tax and shipping. The heatsink 10-pack was added after that check, and the P-FET, PVC and screws above are not included.

## Out-of-date spreadsheets

`coil_launcher_shopping_list_mcu_v2.xlsx` and `coil_launcher_amazon_order_updated.xlsx` predate the 4-coil design (they assume a single 26 AWG coil, one LM317 and the LM358 break-beam comparator). This page supersedes them.
