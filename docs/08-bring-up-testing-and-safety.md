# 08 – Bring-up, testing and safety

Build and test in this order. Each step checks one subsystem before the next one can damage it. Source: `wiring_guide.md` §9, `coil_launcher_design_summary.md` "To check on the bench", and the wiring-diagram notes.

---

## 1. Before any power

- [ ] Every electrolytic in the bank faces the right way (stripe/− side to the − bus). Check all ten twice.
- [ ] Bleeder (5 × 10 k) installed across the bank.
- [ ] 1N5408 on every coil with the stripe toward BANK+; 1N5822 stripe toward BANK+.
- [ ] 10 k gate pull-down on every IRLZ44N.
- [ ] LM317 and MOSFET tabs insulated from heatsinks that could touch each other.
- [ ] Star ground: every ground wire lands on the BANK− terminal; logic ground on its own wire.
- [ ] Fuses: 1 A on the supply, 20 A in the BANK+ lead to the coils (holder rated for it).

## 2. Bring-up order

1. **LM2596:** with nothing connected to its output, set it to **7.0 V** with a meter.
2. **Charger + bank, coil drains disconnected:** supply on (30 V, 1 A limit). Watch the bank charge at ~13 V/s. Turn RV1 so charging stops at **18 V**. Confirm it restarts ~0.3 V lower. Check the LM317s are warm, not too hot to touch. Turn the supply off and confirm the bleeder drains the bank.
3. **Nano + beams:** run the beam/ADC monitor sketch. Confirm beam polarity and that the A0 reading matches the meter on the bank.
4. **Coils:** turn the supply down to about **18 V** (the bank tops out near 14 V). Pulse each coil for 20 ms from the Nano with a steel screw near it. Check nothing gets hot.
5. **Full shots at 30 V:** coils-off speed first, then coils on, then adjust the trip point until the car lands.

## 3. Bench measurements that calibrate the model

The simulator has two big unknowns: the **spiral loss** and the **coil force scale**. These tests pin them down.

| Test | How | What it tells you |
|---|---|---|
| Coils-off speed | Roll the car with coils disabled; time it between two beams of known spacing | ~1.9 m/s at the muzzle → ~25 % spiral loss; ~1.5 m/s → ~40 % |
| Coil force | Time the car between the first and last beam with coils off and with coils on | Set the simulator's force scale to match the measured speed gain |
| Trip point | Adjust RV1 in small steps (window ≈ 2.4 V wide, ~0.05 m/s per volt) | The bank voltage that lands the car on the pad |
| Coil resistance | Multimeter on each wound coil | Expected ~1.63 Ω; peak current ≈ V_bank / (R_coil + ~0.05 Ω) |
| Spiral test section | Roll the car down the printed 90° section | Whether it holds the curve and how fast it exits |
| Snap-latch pair | Print one male/female pair and assemble/disassemble | Fit and snap force before printing everything |
| PVC foot | Press one foot onto pipe | Crush-rib interference and screw hold |

**If the real force is ~2× the model**, even 12 V overshoots: shorten the pulses or use fewer stages. **If it's below ~0.7×**, raise the bank to 26–27 V.

## 4. Safety

- **Stored energy:** ~13.5 J at 24 V, ~8 J at 18.5 V, up to ~17.8 J at the 27.5 V maximum set point (the charger can actually reach only ~26 V ≈ 15.9 J from a 30 V supply).
- Below ~50 V this is **not a shock hazard**, but a short across the bank can arc, spit molten metal, burn you and burst a capacitor. Never short the bank with a tool.
- If all **20** caps are wired in parallel (94 mF; not the design): ~27 J at 24 V, ~35 J at 27.5 V, and the 2 kΩ bleeder takes ~10 minutes to reach 1 V and ~16 minutes by the 5RC figure. Never join an empty bank across a charged one (doc 03 §3).
- **Bleeder time:** ~8 minutes to drain with the supply off. **Measure the bank voltage before touching anything.**
- **Polarity:** a reversed electrolytic can vent violently. Check every cap.
- **Magnets:** N52 discs snap together hard and can pinch skin or shatter; keep fingers clear when handling them.
- **Coils** carry ~15 A pulses and heat ~3 J per shot each; feel them during testing.
- **Glasses** on whenever the bank is charged.
- **Nano:** set the LM2596 to 7.0 V **before** connecting it. 30 V on VIN or 5V will destroy the Nano.
