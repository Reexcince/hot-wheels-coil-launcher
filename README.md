# Hot Wheels Coil Launcher

**Linear Integrated Circuits – Final Project (Fall 2026)**

A toy car with neodymium magnets rolls down a 3D-printed spiral track. At the bottom it enters an inclined launch tube wrapped with **four electromagnet coils**. Infrared break-beam sensors detect the car, an **Arduino Nano** fires each coil in turn from a **47 mF capacitor bank**, and the car is thrown out of the tube, across a gap, and onto a landing tray **1 ft (305 mm) across and 1 ft up** from the muzzle. The tray feeds a return path back to the top of the spiral, so the car can loop.

The required op amp / linear IC content is the **capacitor-bank charge controller**: an LM393 comparator with hysteresis and a TL431 2.5 V reference turns the LM317 constant-current chargers off when the bank reaches an adjustable set point. The bank voltage sets how hard the car is thrown, so this analog loop is what makes the car land on the tray.

> **Status (Dec 9, 2026):** Design is complete on paper and in CAD. Most of the track has been printed; the redesigned tube, `spiral_18` reprint, tube saddle, PVC supports and `spiral_02` / `tray_neck_half` are in CAD only (plates 6–9, not printed). Electronics are not built yet (the wiring diagram now includes a breadboard split, a perfboard plan with the board's own hole letters, a solder-side view and an interactive checklist), firmware is not written yet, and no coil has been wound or tested. An automatic coil winder is designed ([docs/11](docs/11-coil-winder.md)); as of Dec 9 its spindle motor has been run from a Nano and the traverse motor works with one of the two driver modules, the other module is suspect, and no record shows its mechanical parts printed. After the plate 6 print, the tube_A/tube_B joint was loose and the tube_A latch arms broke; the tube joint, latch and transition were redesigned in CAD on Nov 24-25 ([doc 06 §4e](docs/06-track-and-mechanical.md), [`cad/tube-v3/`](cad/tube-v3/)) but not printed or tested. A hand-winding drum spindle was printed and assembled (Nov 27, [doc 06 §5b](docs/06-track-and-mechanical.md)); no coil is recorded as wound. Every performance number in this repo is a **model estimate** (force estimate good to about 2–3×) until bench tests replace it. See [docs/09-open-issues.md](docs/09-open-issues.md).

---

## How it works in one paragraph

Gravity does most of the work: the car starts about 450 mm above the bottom of the launch tube and reaches roughly 1.5–1.9 m/s by the time it enters. That is not quite enough to reach the tray, so the four coils add the last ~0.11–0.16 J. Each coil is pulsed by its own logic-level MOSFET (IRLZ44N) when the car's magnet is about 50 mm before the coil's centre, and switched off about 5 mm before the centre so it doesn't pull the car backwards. A bench supply at 30 V charges the bank through four LM317 current sources (0.6 A total). The comparator stops charging at a set voltage (about 18–19 V expected), and the bank voltage is the "power knob": roughly 0.05 m/s of muzzle speed per volt.

```
 30 V supply ─ fuse ─ P-FET switch ─ 4× LM317 (0.6 A) ─ 1N5822 ─┐
                         ▲                                      │
          LM393 + TL431 comparator (trip point = pot)◄── divider┤
                                                                ▼
                                          10 × 4700 µF bank (47 mF, ~13.5 J @ 24 V)
                                                                │ 20 A fuse
                       ┌───────────┬───────────┬───────────┐────┘
                     coil 1      coil 2      coil 3      coil 4   (1N5408 flyback across each)
                       │           │           │           │
                    IRLZ44N     IRLZ44N     IRLZ44N     IRLZ44N
                       ▲           ▲           ▲           ▲
 IR beams 1–4 ──► Arduino Nano D2–D5 ── D6–D9 (100 Ω gate resistors, 10 k pull-downs)
```

---

## Repository map

| File | What's in it |
|---|---|
| [docs/01-project-history.md](docs/01-project-history.md) | Chronological story of the project, chat by chat: how the idea and design evolved and why decisions were made |
| [docs/02-system-overview.md](docs/02-system-overview.md) | How the whole machine works: energy flow, the shot sequence, subsystems and how they interact |
| [docs/03-electronics.md](docs/03-electronics.md) | Full wiring guide: every block, pin map, reference designators, star ground, how each circuit works |
| [docs/04-bill-of-materials.md](docs/04-bill-of-materials.md) | Parts list with values, ratings and sources, plus the parts still to buy |
| [docs/05-coils-physics-and-simulation.md](docs/05-coils-physics-and-simulation.md) | Coil design, the launch simulator, landing window, energy budget and the calculations behind them |
| [docs/06-track-and-mechanical.md](docs/06-track-and-mechanical.md) | Spiral track, snap-latch joints, print plates, PVC support system, launch tube, coil-winding jig, car |
| [docs/07-firmware.md](docs/07-firmware.md) | Control logic specification for the Nano (firmware not written yet) |
| [docs/08-bring-up-testing-and-safety.md](docs/08-bring-up-testing-and-safety.md) | Step-by-step bring-up, bench measurements that calibrate the model, and safety |
| [docs/09-open-issues.md](docs/09-open-issues.md) | Open issues, unverified assumptions, known conflicts between documents, and next steps |
| [docs/PROGRESS.md](docs/PROGRESS.md) | Dated progress log: what changed each day, what is built, open issues, next steps |
| [docs/10-glossary.md](docs/10-glossary.md) | Terms and abbreviations for readers new to the project |
| [docs/11-coil-winder.md](docs/11-coil-winder.md) | Automatic coil winder (Nano, 2 steppers, lead screw): design, settings, parts, status |
| [cad/](cad/) | Tube v3 (flange joint, latch, 70 mm transition), hand-winding spindle (STEP, 3MF, build scripts) and the printable capacitor holder (`cap_holder_10.stl`, `cap_holder_20.stl`, generator script) |
| [winder/](winder/) | `coil_winder.ino`, `motor_test.ino` and `motor_test_serial.ino` for the winder |

## Key numbers (all estimates unless marked)

| Item | Value |
|---|---|
| Car | Hot Wheels car, 29.4 W × 15.5 H × 78.7-83 L mm per the owner (earlier measurement 32 × 80 × 15 mm), ~40 g with 3 stacked N52 8 × 5 mm disc magnets; cannot be changed (doc 09 §C.10) |
| Target | Landing tray front edge 305 mm across, 305 mm up from muzzle |
| Muzzle speed needed | 2.90–3.02 m/s to land on the pad; aim ≈ 2.95 m/s (window only ±2%) |
| Launch tube | 65° incline, 176 mm straight, 44 mm OD / 40 mm ID |
| Coils | 4 × 200 turns 22 AWG, 20 mm wide, 8 layers × 28 turns, ~1.63 Ω, ~2.0 mH, ~30.8 m wire each |
| Capacitor bank | 10 × 4700 µF 35 V in parallel = 47 mF; ~13.5 J at 24 V (the owner has 20; doc 03 §3 has the arithmetic for 20) |
| Charger | 4 × LM317 current sources, 8.2 Ω each → 0.152 A each, 0.6 A total |
| Supply | 30 V / 10 A bench supply, current-limited to 1 A |
| Expected trip point | ~18–19 V (set on the bench) |
| Bank draw per shot | ~9–11 J (coil efficiency ~1–2%) |

## Related material outside this repo

These live in the Claude project "Final Project" and are private to the owner unless shared:

- **Interactive launch simulator:** https://claude.ai/artifact/GfMrSTq9BscxwHRyj3t1sx
- **Printable 8-sheet wiring diagram:** https://claude.ai/artifact/AMB4bjsqTPbhik8xP7Fw6x (also `coil_launcher_wiring.pdf`)
- **Current 13-sheet wiring diagram (breadboard split, perfboard front and solder-side views, lettered holes):** https://claude.ai/artifact/MLccfNJNhUwqaSHpygpRrW
- **Interactive perfboard build checklist (85 wires, 42 parts, zoom, front/back):** https://claude.ai/artifact/PXWjqQHp47FXGi7e1kEL1M
- **CAD:** `track_v2.step` (older full-track model, 586 KB) in the project; the current `track_v3` geometry, STL/3MF print plates and generating Python scripts were delivered as files in the chats (see [docs/06](docs/06-track-and-mechanical.md)).
- **Spreadsheets:** `coil_launcher_shopping_list_mcu_v2.xlsx`, `coil_launcher_amazon_order_updated.xlsx` (out of date: they predate the 4-coil design).

## Safety summary

The bank stores about **13.5 J at 24 V** (up to ~16 J at the maximum 27.5 V set point). Below 50 V this is not a shock hazard, but a short can arc, spit molten metal and burst an electrolytic capacitor. Check every capacitor's polarity, keep the bleeder installed (the bank takes ~8 minutes to drain), measure before touching, wear safety glasses, and set the LM2596 buck to 7.0 V **before** connecting the Nano. Full details in [docs/08](docs/08-bring-up-testing-and-safety.md).

## Credits

Designed by the project owner with design, calculation and CAD assistance from Claude (Anthropic) across a series of chats from Nov 4 to Dec 8, 2026. This documentation was compiled from those chats and the project notes.
