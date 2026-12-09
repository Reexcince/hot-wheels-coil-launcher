# 05 – Coils, physics and the launch simulator

Source: `coil_launcher_design_summary.md` (Nov 16–20, 2026) and the coil / simulation chats. **Every number here is a model estimate.** The coil force model is first-principles and good to about 2–3×; the spiral loss is a guess. The bench tests in [doc 08](08-bring-up-testing-and-safety.md) exist to replace these estimates with measurements.

---

## 1. The goal in physics terms

Throw a ~40 g car (with magnets) so that it lands on a pad whose open front edge is **305 mm across and 305 mm up** from the muzzle, with the barrel at **65°**.

## 2. Landing window (from `track_v3_latched_parts.step`)

- Car modelled as a box of about 40 g (computed before the car dimensions in doc 06 §1 were confirmed; **not re-run** with the 78.7 × 29.4 × 15.5 mm car), flying without rotating and tilted 65° like the barrel, so its **rear wheels** must clear the pad's front edge (the earlier point-mass model ignored the car's length).
- Pad floor slopes down 5°; the pad ends 480 mm out; the chute narrows to 46 mm by about 625 mm out.

| Muzzle speed | Result |
|---|---|
| < 2.90 m/s (0.168 J) | Hits the pad's front edge / falls short |
| 2.90–3.02 m/s (≤ 0.182 J) | Lands on the pad |
| up to 3.18 m/s (0.20 J) | Lands before the chute narrows |
| **Aim: ~2.95 m/s** | |

The speed window on the pad is only about **±2 %**. **Repeatability, not power, is the main challenge.** That is why the bank voltage is regulated by a comparator and why the Nano measures speed between beams.

Superseded figures: an earlier 3.25 m/s prediction would overshoot to the narrow chute; an earlier 2.71 m/s requirement ignored the car's length.

## 3. Ballistics check (for readers)

For launch angle θ = 65° and a target Δx = Δy = 0.305 m from the muzzle, the point-mass speed comes from

```
Δy = Δx·tanθ − g·Δx² / (2 v² cos²θ)
v² = g·Δx² / (2 cos²θ (Δx·tanθ − Δy))
   = 9.81 × 0.305² / (2 × 0.1786 × (0.654 − 0.305))  ≈ 7.3  →  v ≈ 2.71 m/s
```

That is the old 2.71 m/s figure. Accounting for the car's 80 mm length (rear wheels must clear the edge) raises it to 2.90 m/s.

## 4. Coil design (recommended build)

| Parameter | Value |
|---|---|
| Stages | 4 coils, each with its own IRLZ44N, 1N5408 and IR beam |
| Magnet | 3 stacked N52 discs, 8 mm × 5 mm, on the car |
| Turns | 200 (8 layers × 28 turns) |
| Width | 20 mm |
| Wire | 22 AWG enamelled copper |
| Former | Wound directly on the 44 mm OD / 40 mm ID printed tube |
| Wire per coil | ~30.8 m (101 ft); four coils ≈ 404 ft of the 505 ft spool |
| Resistance | ~1.63 Ω |
| Inductance | ~2.0 mH |
| Coil OD | ~67 mm at 8 layers (estimate) |
| Spacing | 32 mm centre to centre (20 mm coil + 12 mm gap); first centre 40 mm from barrel entry; 40 mm of tube after the last coil (original layout — the newest tube redesign leaves space without fixing spacing yet) |

**Sensitivity.** The result is flat for 160–280 turns and 15–30 mm width. Re-checked on the track_v3 geometry: 15–20 mm wide and 200–280 turns are best, within about 2 % of each other. Exact winding count doesn't matter much; winding tight against the tube does (force scales roughly as 1/a² with coil radius a).

**Pulse timing.** Each coil switches **on when the magnet is ~50 mm before the coil centre** and **off ~5 mm before the centre**.

### How the coil choice evolved
1. First guess: 200 turns of 26 AWG on a 40 mm tube, ~27 m, ~3.5–3.7 Ω, ~2.5 mH, ~6.5–7 A at 24 V. (The early spreadsheet's 1.5 Ω / 16 A was too optimistic for 26 AWG.)
2. Force estimate: ~0.4 N on one 8 mm magnet (26 AWG), ~1 N (22 AWG) → 5–10 mJ per stage; ~22–70 mJ needed → one coil isn't enough.
3. Switched to 22 AWG (~2.6× the force), stacked magnets, multiple stages.
4. Simulator optimisation → 4 stages, 3 magnets, 200 turns × 20 mm.

## 5. The launch simulator

Interactive page: https://claude.ai/artifact/GfMrSTq9BscxwHRyj3t1sx (private to the owner unless shared).

**What it models**
- The car starts **at rest** at the top of the spiral and rolls down; entry speed into the barrel is computed from the drop height, not typed in.
- A **spiral energy loss** fraction (default 25 %, slider) for wheel friction, joints and bends.
- Inside the barrel: gravity along the 65° slope, rolling friction coefficient 0.02, plus the force from each coil.
- Coil current from the capacitor discharge through the coil's R and L; force on the magnet stack from the coil's field gradient; force scale adjustable to match bench data.
- Bank voltage, number of capacitors, number of stages, turns, width and pulse timing are adjustable.

**Re-run on track_v3 (Nov 16)**
- Car assumed to start at rest where it lands (pad floor ~z 515 mm); straight barrel starts at z 62 mm, so the **drop is ~453 mm**.

| Case | Muzzle speed |
|---|---|
| Coils off, 25 % spiral loss | ~1.9 m/s |
| Coils off, 40 % loss | ~1.5 m/s |
| 10 caps, 24 V, model force, 25 % loss | 3.22 m/s (too fast, overshoots) |
| 10 caps, 24 V, model force, 40 % loss | 2.97 m/s |
| 10 caps, 24 V, half model force | 2.62 / 2.33 m/s (short) |
| 6 caps, model force, 25 % loss | 3.03 m/s (but short if force is lower) |

Keep all 10 caps for margin.

**Speed control:** about **0.05 m/s per volt** of bank voltage, so the landing window is about **2.4 V wide**. Set the comparator trip point to the voltage that lands the car — about **18–19 V** if the model is right and loss is 25 %.
- If the real force is ~2× the model, even 12 V overshoots: shorten the pulses or use fewer stages.
- If it's below ~0.7× the model, raise the bank to 26–27 V (needs the full 30 V supply; caps are rated 35 V).

**Earlier results (shallower spiral, superseded):** clearance ~107 mm; 3.25 m/s against 2.71 m/s needed; still clears down to ~54 % of modelled force; 3 coils + 2 magnets ≈ 6 mm clearance; 1 coil + 1 magnet ≈ 187 mm short.

## 6. Energy budget

| Item | Value |
|---|---|
| Car's height above muzzle at start | ~290 mm (gravity supplies most of the energy) |
| Kinetic energy needed at muzzle | 0.168–0.182 J |
| Coil work needed per shot | ~0.11 J (25 % spiral loss) to ~0.16 J (50 % loss) |
| Bank draw per shot | ~9–11 J at 24 V (~1–2 % efficiency) |
| Usable bank energy, 24 V → 13 V | ~9.5–10 J (½ × 0.047 × (24² − 13²)) |
| Charge removed per shot | ~0.52 C (0.047 F × 11 V) → ~0.9 s to replace at 0.6 A |
| Heat per coil per shot | ~3 J (~1.6 W average at one shot per 2 s) |

The Nano should time the car between the first two beams and adjust the later pulses to absorb shot-to-shot entry-speed changes.

The four coils share one bank, so the ~10 J / 24 V to 13 V figure is the total over all four pulses, not per coil. With 20 caps in parallel the same shot would sag about half as many volts (about 24 V to 18.5 V; an inference, not a simulator result). See doc 03 §3.

## 7. Why not a much bigger bank? (the 100 J question)

The owner asked how to store 100 J and release it in 1 ms. That is 100 kW average. At 24–30 V it would need thousands of amps through milliohm wiring and a few-turn coil; the 200-turn, 2 mH coil limits current rise to ~12 A/ms and could absorb only ~1 J in 1 ms. Real 100 J / 1 ms builds use 200–450 V pulse capacitors and an SCR or IGBT, which brings real shock danger. The launcher needs only ~0.1–0.2 J of coil work, so the 13.5 J bank is already ample. **Not pursued.**

## 8. Component stress check (from the power-calculation chat)

| Part | Rating | Use here |
|---|---|---|
| IRLZ44N | 55 V, 47 A continuous, ~160 A pulsed, ~25 mΩ at 5 V gate | ~15 A pulses at ≤ 27.5 V — comfortable |
| 1N5408 | 3 A average, ~200 A surge | Carries the coil's decay current briefly after turn-off |
| 16 AWG wire | ~13 mΩ/m | Keep loops ≤ 30 cm |
| LM317 | 1.5 A, 40 V across it | 0.15 A each; ≤ 30 V across |
| Caps | 35 V | ≤ 27.5 V |

## 9. Measured travel time on the printed track (Nov 24, 2026)

The owner timed the car from rest at the highest edge of the funnel to the launch tube, on bare printed PETG with no padding on the funnel yet. What exactly was timed (finished track or part of it) was not confirmed.

| Run | Time | Notes |
|---|---|---|
| Slowest | 5.3 s | car rubbed against the funnel side wall |
| Fastest | 4.5 s | car centered, walls not touched |

- *Estimate (Nov 24, hand calculation, not a simulation):* about 4 s (range 3–6 s), assuming the same fraction of gravity is lost everywhere and the sim's 1.9 m/s coils-off muzzle speed. About 3.3 s of that is the 5° return path (about 1.67 m) and about 0.8 s the spiral (about 1.19 m).
- *Refit to the measurements (estimate):* about 1.8 m/s at the tube for 4.5 s and about 1.5 m/s for 5.3 s, in line with the 25–40 % loss range in §5. The coils must add the rest of the roughly 2.95 m/s needed, and the landing window is about ±2 % of speed.
- Wall rubbing in the funnel costs about 0.8 s (18 %). Padding may slow the car further (soft linings add rolling resistance); pad only the landing spot, keep it thin and firm, and retime after adding any padding (suggestion, untested).

