# 10 – Glossary

| Term | Meaning |
|---|---|
| **AWG** | American Wire Gauge. Smaller number = thicker wire. 16 AWG ≈ 1.3 mm, 22 AWG ≈ 0.64 mm, 24 AWG ≈ 0.51 mm diameter. |
| **Bank** | The capacitor bank: 10 × 4700 µF capacitors in parallel (47 mF) that store the energy for each shot. |
| **BANK+ / BANK−** | Positive and negative terminals of the bank. BANK− is also the star-ground point. |
| **Bleeder** | Resistors permanently across the bank that slowly drain it when power is off. |
| **Break-beam** | An IR emitter and receiver facing each other across the tube; the car blocks the beam as it passes. |
| **Buck converter** | A switching regulator that steps voltage down efficiently (LM2596: 30 V → 7 V). |
| **Coil stage** | One coil plus its MOSFET, flyback diode and beam sensor. There are four. |
| **Coilgun / coil launcher** | A device that accelerates a magnetic or ferromagnetic projectile with pulsed electromagnets. |
| **Comparator** | A circuit (here an LM393) whose output switches depending on which of two input voltages is higher. |
| **Constant-current source** | A circuit that delivers a fixed current regardless of load voltage (here LM317 + 8.2 Ω). |
| **Darlington** | Two bipolar transistors in one package giving very high current gain (TIP122 NPN, TIP127 PNP). |
| **Dropout** | The minimum voltage a linear regulator needs across it to keep regulating (~2 V for the LM317 here). |
| **Flyback diode** | A diode across an inductor that carries the coil's current when the switch turns off, preventing a destructive voltage spike. |
| **H2D** | Bambu Lab H2D dual-nozzle 3D printer used for the parts. |
| **Hysteresis** | Two different switching thresholds (on/off), so a comparator doesn't chatter near the trip point. |
| **IRLZ44N** | Logic-level N-channel MOSFET; fully on with 5 V on the gate. Switches each coil. |
| **IRF9540N** | P-channel MOSFET used as the high-side charge switch (Q1). |
| **LM317** | Adjustable linear regulator, used here as a current source. |
| **LM393** | Dual open-collector comparator. |
| **Muzzle** | The top exit of the launch tube. |
| **N52** | Grade of neodymium magnet (one of the strongest common grades). |
| **PETG** | 3D-printing plastic tougher and more flexible than PLA; used for latches, tube and supports. |
| **Pull-down / pull-up** | A resistor that holds a signal at ground / supply when nothing is driving it. |
| **Schottky diode** | A diode with a low forward drop (~0.5 V); 1N5822 here. |
| **Snap-latch** | The glue-free joint between printed track pieces: barbed hook arms on one piece clip into pockets on the next. |
| **Star ground** | A grounding scheme where every ground wire returns separately to one point, so high-current return paths don't disturb sensitive circuits. |
| **STEP / STL / 3MF** | CAD solid format / triangle-mesh format / 3D-printing package format (can include print settings). |
| **TL431** | Adjustable shunt voltage reference; with cathode tied to REF it makes 2.5 V. |
| **Trip point** | The bank voltage at which the comparator stops charging; set by the 10-turn pot RV1. |
| **VERIFY** | A marker in the docs for a pinout or polarity that depends on the exact part received. |
