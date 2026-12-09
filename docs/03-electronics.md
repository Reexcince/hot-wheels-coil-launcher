# 03 – Electronics and wiring

Source: `wiring_guide.md` (Nov 19, 2026) and `wiring_diagram_note.md` (Nov 20, 2026) from the project, with explanations added. The circuit here is exactly the one in the guide. Where documents disagree, the conflict is listed in [doc 09](09-open-issues.md) rather than silently resolved.

The pin assignments are a proposed design (the project had no pin map before). Items marked **VERIFY** depend on the exact parts received.

A printable 8-sheet drawing of this circuit exists: https://claude.ai/artifact/AMB4bjsqTPbhik8xP7Fw6x (sheets: 1 Overview, 2 Charger, 3 Cut-off, 4 Bank, 5 Coil stage ×4, 6 Nano + IR beams, 7 Star ground, 8 Pinouts + safety + bring-up).

---

## Reference designators

The guide itself has none; these were assigned by the wiring diagram and are used throughout.

| Ref | Part | Ref | Part |
|---|---|---|---|
| F1 | 1 A fuse (supply) | U1–U4 | LM317 current sources |
| F2 | 20 A fuse (bank → coils) | U5 | LM393 dual comparator |
| Q1 | P-channel MOSFET, IRF9540N-style (charge switch) | U6 | TL431 2.5 V reference |
| Q2 | TIP122 NPN Darlington (gate driver for Q1) | U7 | LM2596 buck module |
| Q3–Q6 | IRLZ44N (coil switches 1–4) | U8 | Arduino Nano |
| D1 | 1N5822 Schottky (charger blocking) | D2–D5 | 1N5408 (coil flyback) |
| R1–R4 | 8.2 Ω ½ W (charger current set) | R5–R13 | Cut-off network |
| RV1 | 10 k 10-turn pot (trip point) | R14–R18 | 10 k bleeder (5 in parallel) |
| R19–R22 | 100 Ω gate resistors | R23–R26 | 10 k gate pull-downs |
| R27–R31 | 10 k beam pull-ups | R32/R33 | 100 k / 10 k A0 divider |
| C1–C10 | 4700 µF 35 V bank | C11–C15 | small decoupling caps |

Net names: `+30V`, `CHARGE_RAIL` (Q1 drain → LM317 inputs), `CHARGE_BUS` (LM317 outputs → D1), `BANK+`, `BANK−`, `2V5_REF`, `GATE1–4`, `BEAM1–4`, `LOGIC_GND`.

---

## 1. Block diagram

```
30 V bench supply (+) --[1 A fuse]--+-- P-FET charge switch --> 4x LM317 current sources --> 1N5822 --> BANK +
                                    |                                                                    |
                                    +-- LM393 / TL431 cut-off (VCC)                                  [20 A fuse]
                                    |                                                                    |
                                    +-- LM2596 buck (set to 7.0 V) --> Nano VIN              coils 1-4 (1N5408 across each)
                                                                                                         |
Nano D6-D9 --[100 ohm]--> IRLZ44N gates (10 k gate to source)                  IRLZ44N drains; sources --> BANK -
IR receivers --> Nano D2-D5 (+ D10 for an optional entry beam)
Nano A0 <-- bank voltage divider

ALL grounds meet at ONE point: the BANK - terminal (star ground).
```

## 2. Power and grounds

- Bench supply: set **30.0 V, current limit 1 A**. Its output button is the main switch.
- Supply + goes through the 1 A fuse (F1). Everything that needs +30 V (P-FET source, LM393 VCC, TL431 bias, pull-ups, LM2596 input) connects **after** the fuse.
- Supply − goes straight to the **BANK − terminal. That terminal is the star ground.**
- Run **one separate 24 AWG wire** from the star ground to each of: Nano GND; LM393 pin 4 / TL431 anode / TIP122 emitter / dividers (logic ground); LM2596 IN−.
- The MOSFET sources connect to BANK − with their own short 16 AWG wires. **Do not route logic ground through the coil current path.**

**Why a star ground?** Each coil pulse is ~15 A. Even a few milliohms of shared wire between the coil return and the logic ground would lift the Nano's and comparator's ground by tens of millivolts to volts during a pulse, causing false beam reads, ADC errors or comparator chatter. With a star ground, the only shared point is the bank terminal itself.

## 3. Capacitor bank

- **10 × 4700 µF 35 V in parallel** between two bus bars (16 AWG or copper strip). Stripe (−) side of every cap to the − bus. **Double-check every cap before power.** A reversed electrolytic can vent or burst.
- **Bleeder:** 5 × 10 k in parallel across the bank (2 k total, ~0.06 W each at 24 V). Time constant 2 k × 47 mF = 94 s; ~8 minutes (5τ) to drain.
- **20 A fuse (F2)** in the BANK + lead going to the coils.

Stored energy E = ½CV²: 13.5 J at 24 V, 8.0 J at 18.5 V, ~17.8 J at 27.5 V (see doc 09 about the safety-note figure).

**All four coils share this one bank.** Every coil MOSFET returns to the same BANK− and every coil draws from the same BANK+, so the bank voltage steps down with each pulse and is refilled only after the whole shot. The simulator estimate is ~10 J per shot, 24 V down to about 13 V; because a pulse into a fixed coil draws less charge at lower voltage, the later pulses take smaller steps and the last coil starts from a lower voltage than the first. The 0.6 A charger is too small to matter during the pulses. The trip point is expected to be 18–19 V, not 24 V, so the real sag should be smaller in volts. All of this is a model estimate (force good to ~2–3×); bring-up step 4 pulses each coil to check it.

### Using 20 capacitors instead of 10 (Dec 2–3, 2026; arithmetic only, not adopted)

The owner said on Dec 2 that they have 20 of the 4700 µF caps. The design and every number in these docs use 10. The two banks can stay separate; the arithmetic for all 20 in parallel (94 mF) is:

| | 10 caps (47 mF) | 20 caps (94 mF) |
|---|---|---|
| Energy at 18 / 24 / 26 / 27.5 V | 7.6 / 13.5 / 15.9 / 17.8 J | 15.2 / 27.1 / 31.8 / 35.5 J |
| Charge from empty to 24 V at 0.6 A | 1.9 s | 3.8 s |
| Charge from 13 V to 24 V | 0.9 s | 1.7 s |
| Heat in the four LM317s, empty to 24 V (assumes ~28.25 V across them at the start) | ~18 J (~2.4 W each for 1.9 s) | ~37 J (~2.4 W each for 3.8 s) |
| Bleeder (2 kΩ): 24 V to under 5 V / to 1 V / the "5RC" figure | 2.5 / 5 / 8 min | 4.9 / 10 / 16 min |

- A 1 kΩ bleeder (ten 10 kΩ in parallel, ~0.58 W total at 24 V, ~0.06 W each) halves every bleed time.
- If a shot removes the same charge as the 10-cap case (~0.52 C, inferred from the BOM's 13 V to 24 V recharge, not measured), the 20-cap bank would sag only about 5.5 V (24 V to ~18.5 V) and recharge in about 0.86 s, so the later coils would see a higher voltage and push slightly harder. The simulator has **not** been re-run for 20 caps. The 10-cap run already overshoots the pad at 24 V, so the trip point would have to come down.
- A short across 20 caps dumps twice the energy (27 J at 24 V): keep bank bus wires short and solid.
- **Staged charging does not work with a simple switch.** Connecting an empty second bank across a charged first bank makes both settle at half the voltage (24 V to 12 V; 13.5 J to 6.8 J, the rest lost as heat and sparks). The inrush is limited only by the wiring: about 1,200 A for 20 mΩ. A second bank has to charge by its own path and join only when its voltage is within about 0.5 V of the first. Two ways were sketched in the chat and neither was designed: (1) a second P-FET charge switch plus a power N-FET to join the banks and a second divider on A1; (2) a "reserve" bank that refills the first bank after each shot through a 0.5–1 Ω resistor (about 10 A at 5–10 V of difference).
- Recommendation given: build the first 10-cap bank to the guide and keep the other 10 as a spare. A printed holder for 20 caps (two 10-cap banks) or for one bank is in [`cad/`](../cad/) (doc 06 §4f).

## 4. Charger (4 identical LM317 current sources)

LM317 pinout (TO-220, text facing you, legs down): **ADJ, OUT, IN**. The tab is OUT, so insulate it from the heatsink if heatsinks can touch.

```
charge rail (P-FET drain) --- IN [LM317] OUT ---[8.2 ohm]---+--- charge bus ---|>|--- BANK +
                                  ADJ ---------------------+              1N5822 (stripe toward BANK +)
```

- Build 4 of these. All IN pins go to the charge rail. The four junctions (8.2 Ω resistor / ADJ) join into one charge bus.
- Charge bus to the 1N5822 anode; cathode (stripe) to BANK +.
- Each LM317 on its own heatsink with a silicone pad and insulating washer.

**How it works.** The LM317 always holds 1.25 V between OUT and ADJ. With ADJ tied to the far side of the 8.2 Ω resistor, the resistor always has 1.25 V across it, so the current is fixed at 1.25 / 8.2 = **0.152 A** regardless of bank voltage. Four in parallel give **0.61 A**. A plain voltage regulator would dump huge current into an empty bank; a current source charges it linearly (dV/dt = I/C ≈ 13 V/s).

| Quantity | Value |
|---|---|
| Resistor dissipation | 1.25 V × 0.152 A = 0.19 W (½ W part) |
| LM317 dissipation, empty bank | ~4.2 W each (short burst) |
| LM317 dissipation from 13 V | ~2.3 W each |
| Recharge 13 → 24 V | ~0.9 s |
| Empty → 24 V | ~1.9 s |
| Highest bank voltage from 30 V | ~26 V (30 − 0.5 Schottky − 1.25 sense − ~2 dropout) |

*History:* the design originally had two LM317s and claimed 0.6 A; two only give 0.3 A. Four were adopted.

## 5. Charge cut-off (comparator) — the op amp / linear IC block

Pinouts:
- **LM393 (DIP-8):** 1 OUT A, 2 IN A−, 3 IN A+, 4 GND, 5 IN B+, 6 IN B−, 7 OUT B, 8 VCC.
- **TL431 (TO-92, flat face toward you, legs down):** REF, ANODE, CATHODE. **VERIFY against your part's datasheet.**
- **P-FET (IRF9540N-style TO-220):** G, D, S. **Must be bought separately** (see doc 09).
- **TIP122 (TO-220):** B, C, E.

```
+30 V --[10 k]--+-- TL431 cathode, tied to TL431 REF  (= 2.5 V node)      TL431 anode -> GND
                +--[1 k]-- LM393 pin 3 (+) --[1 M]-- LM393 pin 1 (OUT)
+30 V ---------- LM393 pin 8 (VCC), 100 nF to GND;  pin 4 -> GND
+30 V --[10 k]-- LM393 pin 1 (OUT) --[10 k]-- TIP122 base;  TIP122 emitter -> GND
+30 V ---------- P-FET source --[10 k]-- P-FET gate --[10 k]-- TIP122 collector
                 P-FET drain -> charge rail (LM317 IN pins)
BANK + --[100 k]--+-- LM393 pin 2 (-), 100 nF to GND
                  +--[10 k]--[10 k 10-turn pot, wiper tied to one end]-- GND
Unused half: pin 5 -> GND, pin 6 -> 2.5 V node, pin 7 open.
```

- Do not put a capacitor directly on the TL431 (some values make it oscillate).
- 5 % resistors are fine because the pot is set by measuring the bank voltage.

**How it works, piece by piece**

1. **Reference.** The TL431 with cathode tied to REF is a 2.5 V shunt regulator. The 10 k from +30 V supplies ~2.75 mA of bias.
2. **Sense divider.** 100 k on top, 10 k + RV1 (0–10 k) on the bottom, so the − input sees V_bank × Rb / (100 k + Rb).
3. **Comparison.** The + input sits at ~2.5 V (via the 1 k). While the divided bank voltage is below 2.5 V, the output (open-collector, pulled up to 30 V by 10 k) is **high**.
4. **Trip point** = 2.5 V × (100 k + Rb) / Rb → **27.5 V** with the pot at 0 (Rb = 10 k), **15 V** with the pot at 10 k (Rb = 20 k).
5. **Hysteresis.** The 1 M from the output back to the + input moves the + input by about 30 V × 1 k / 1 M ≈ 30 mV when the output switches. Scaled up by the divider ratio (~11×), that's about **0.3 V at the bank**: charging stops at the set point and restarts ~0.3 V lower, so it doesn't chatter.
6. **High-side switch.** Output high → 10 k into the TIP122 base → TIP122 on → it pulls the bottom of the 10 k / 10 k gate divider to ground → the P-FET gate sits about 15 V below its source (Vgs ≈ −15 V) → P-FET on → LM317s are powered → charging. Output low → TIP122 off → the 10 k gate-source resistor pulls Vgs to 0 → P-FET off → charging stops.
7. **Filtering.** 100 nF on the − input stops coil-pulse noise from tripping the comparator; 100 nF on VCC decouples the IC.

Logic summary: **bank below set point → output high → TIP122 on → P-FET on → charging. At set point → output low → charging stops. Restarts about 0.3 V lower.**

## 6. Coil stages (build 4)

IRLZ44N pinout (text facing you, legs down): **G, D, S**. The tab is D.

```
BANK + --[20 A fuse]--+-------------+---- (to the other 3 coils)
                      |             |
                   coil n      1N5408 (stripe/cathode toward BANK +)
                      |             |
                      +------+------+
                             |
                       IRLZ44N drain
                       IRLZ44N source --- BANK - (16 AWG, short)
Nano Dx --[100 ohm]-- gate;   gate --[10 k]-- source
```

- The 10 k pull-down keeps coils off while the Nano boots or is unplugged. **Do not leave it out.**
- Keep each coil / diode / MOSFET loop short and in 16 AWG. Twist the coil leads together (reduces loop inductance and radiated noise).
- MOSFETs on heatsinks (4 of the remaining fins); insulate tabs if fins can touch.

**Why each part.** The IRLZ44N is fully on (~25 mΩ) with only 5 V on its gate, so a Nano pin can drive it directly. The 100 Ω limits the gate charging current spike from the pin and damps ringing. The coil (~1.63 Ω, ~2 mH) limits the current to roughly 24 V / 1.63 Ω ≈ 15 A, rising at about V/L ≈ 12 A/ms. When the MOSFET switches off, the coil's current can't stop instantly; without the 1N5408 the drain voltage would spike far above the IRLZ44N's 55 V rating.

## 7. Arduino Nano

Power: LM2596 IN from +30 V (after fuse) and ground. **Set its output to 7.0 V with a meter BEFORE connecting the Nano.** Output to Nano VIN. Add 10 µF + 100 nF ceramic from Nano 5V to GND.

| Nano pin | Connects to |
|---|---|
| VIN | LM2596 output (7.0 V) |
| GND | Star ground (single wire) |
| 5V | Red wire of all IR emitters and receivers |
| D2 | Beam 1 receiver signal (10 k pull-up to 5 V) |
| D3 | Beam 2 receiver signal (10 k pull-up) |
| D4 | Beam 3 receiver signal (10 k pull-up) |
| D5 | Beam 4 receiver signal (10 k pull-up) |
| D10 | Optional entry beam (5th pair) before coil 1 (10 k pull-up) |
| D6 | Coil 1 gate (via 100 Ω) |
| D7 | Coil 2 gate (via 100 Ω) |
| D8 | Coil 3 gate (via 100 Ω) |
| D9 | Coil 4 gate (via 100 Ω) |
| A0 | Bank monitor: BANK + --[100 k]-- A0 --[10 k]-- GND, 100 nF at A0. V_bank = reading × 5 / 1023 × 11 |
| D13 | Onboard LED as a "ready" light |

- Avoid D0/D1 (USB serial) and D13 for gates (it blinks at boot).
- IR modules: emitter red 5 V, black GND. Receiver red 5 V, black GND, white/yellow signal (open collector).
- **VERIFY** receiver polarity with a test sketch (usually LOW when the beam is unbroken, HIGH when broken).
- Run beam wires away from the 16 AWG coil wiring, and twist each signal wire with a ground wire.
- A0 divider: at 27.5 V the pin sees 2.5 V, so it never exceeds 5 V across the full range.

### Nano header order (corrected Nov 22, 2026)

The owner reported that VIN is **not** next to the USB connector. With the USB connector at the top:
- Left column, top to bottom: D1/TX, D0/RX, RST, GND, D2 … D12.
- Right column, top to bottom: D13, 3V3, AREF, A0, A1 … A7, 5V, RST, GND, **VIN** (VIN is at the far end, away from USB).

Earlier wiring sheets drew this column backwards (VIN at the USB end, A7 … A0). That was fixed on sheets 6, 8, 11 and 12 and in the KiCad zip. Pin-to-net connections are unchanged. Check the labels printed on your actual Nano before soldering.

### Build split: breadboard vs. no breadboard (diagram sheets 9–10)

- **Breadboard (low current):** LM2596 module (set to 7.0 V first), Nano on female headers, LM393, TL431, TIP122, R5–R13, RV1, C11/C12, Q1 + R12 (moved to the breadboard Nov 21 at the owner's request: 0.6 A is within a breadboard contact's ~1 A rating, and F1 and the supply limit at 1 A; use firm contacts and short wires, solder Q1 in the final build), the A0 divider, C13/C14, IR modules with their pull-ups.
- **Never on a breadboard:** 30 V supply, F1, the LM317 stages on heatsinks, D1, the capacitor bank and bleeder, F2 (20 A), the coil stages, and the star ground at the BANK− terminal. Use 16 AWG for the thick lines.
- Bench test idea: feed the BANK+ sense wire from a bench supply to set the trip point with RV1 before any bank exists.

### Perfboard plan (diagram sheets 11–13, Nov 22–23, 2026)

- The owner's 7 × 9 cm board is **26 × 31 holes** (confirmed Nov 22; the first draft wrongly assumed 35 × 27 and was recompacted). Screw terminals are 5.08 mm (2 holes apart).
- **On the board:** U5 LM393 (socket), U6 TL431, Q1 P-FET + R12, Q2 TIP122, R5–R13, RV1, C11/C12, the A0 divider R32/R33/C15, the Nano U8 on two 15-pin female headers, C13/C14, beam pull-ups R27–R31, IR receiver/emitter headers, GATE1–4 header, terminals TB1–TB4.
- **Off the board:** the LM2596 module (IN+ from TB1, IN− to star ground, OUT+ to TB4 at 7.0 V, OUT− not wired).
- **Two ground nets stay separate on the board:** LOGIC_GND (TB3) and NANO_GND (TB4), each by its own wire to the star ground at BANK−. BANK+ sense enters at TB2-2 and feeds both R10 (cut-off divider) and R32 (A0 divider).
- Jumpers are solder-side point-to-point. The layout was checked by script for hole collisions and net conflicts (none), but routing lines are schematic: verify each net with continuity before power (list on sheet 12). The A0 jumper is a long run; use insulated wire.
- Sheet 13 is a back (solder-side) view, mirrored left to right. An interactive build checklist (85 wires, 42 parts, with a front/back toggle) was published as a separate page.
- **Nov 22–23:** U6 was moved one hole toward the Nano (REF, A, K now at holes j-i, i-i, h-i, i.e. numeric (22,9), (23,9), (24,9)); sheets 11 and 13, the PDF and the checklist were regenerated. C11 was also moved one hole to the right, to l-k and j-k (numeric (20,11), (22,11)). The nets were not re-traced after either move, so re-check wires near U6 and C11.
- **Hole names (Dec 8):** the owner's board is lettered, not numbered. Read from the **back**, columns run a–z then aa–ae from left to right along the long edge (31 holes) and rows run a–z from top to bottom (26 holes). A hole is written column-row, for example `q-k`. The front (component) view is the mirror image: its columns run ae to a from left to right and its rows still run a–z top to bottom. This assumes the board is flipped like a page, left to right; confirm if it is flipped end over end. The letters appear on all four edges of sheets 11 and 13 and the checklist, which shows only letters, no numbers.
- **IR headers on the perfboard (Dec 8):** five 2-pin emitter headers E1–E5 (GND on row u, 5V on row v: E1 u, E2 t, E3 s, E4 r, E5 q) and five 3-pin receiver headers (SIG row t, GND row u, 5V row v: B1 column ac, B2 aa, B3 y, B4 w, BE p). Receivers go to Nano D2, D3, D4, D5 and D10 through the 10 kΩ pull-ups R27–R31. Wires: emitter red = 5 V, black = GND; receiver red = 5 V, black = GND, white or yellow = signal, per the guide; check against the actual modules and the test sketch. The headers are drawn as 2.54 mm pin headers (one hole apart). If the module wires are bare, soldering them straight into the holes works the same way (use a cable tie or glue as strain relief); screw terminals would need the bottom row redrawn because 5.08 mm blocks are two holes apart.
- **Use all five beams:** the optional fifth (entry) beam lets the Nano measure speed before coil 1; without it coil 1 uses a fixed pulse. The perfboard already has room for it (E5, BE, R31, D10).
- **Interactive checklist (Dec 8):** it now opens on the back (letter) view, has a front/back toggle, and has zoom (− / + / Fit buttons, Ctrl or ⌘ + scroll, pinch) and drag to pan; ticks are shared between the views.
- Generator code (`perf_layout.py` etc.) lives in the chat workspace and is not stored in the project.
- An EasyEDA/KiCad 5.1 zip (net-label schematic, no footprints) and `netlist.csv` were sent in the chat; import untested.

## 8. Beam placement

- Put one beam just upstream of each coil (in the gap between coils), drilled straight across the tube at the height of the car body.
- Measure **d** = distance from the car's nose to the magnet stack centre. A beam placed at (coil centre − 50 mm + d) fires the coil exactly when the magnet is 50 mm before the coil centre.
- If that spot is under a coil winding, put the beam anywhere upstream and let the Nano wait: delay = (distance from the beam to that spot) / measured speed. Switch off after a further 45 mm of travel (50 mm before to 5 mm before centre).
- Use the optional entry beam with beam 1 to measure speed before coil 1. Otherwise coil 1 uses a fixed pulse (about 24 ms at 1.9 m/s).

## 9. Wire gauges

| Path | Gauge | Reason |
|---|---|---|
| Bank bus, coil / MOSFET / flyback loop | 16 AWG silicone | ~15 A pulses; resistance matters more than heating |
| Charger (0.15 A per branch, 0.6 A combined), comparator, beams, Nano | 24 AWG stranded | Low current |
| Coil winding | 22 AWG enamelled magnet wire | Chosen over 26 AWG for ~2.6× the force |

Bring-up order and safety are in [doc 08](08-bring-up-testing-and-safety.md).
