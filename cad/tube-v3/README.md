# Tube v3 CAD (Nov 24-25, 2026): flange joint, latch B, 70 mm transition

CAD only, not printed. Built with build123d (0.13) from the owner's path table and `spiral_18_reprint_INPUT.step`. Details and open items: [doc 06 §4e](../../docs/06-track-and-mechanical.md).

| File | What |
|---|---|
| `tubeA.step`, `tubeB.step`, `spiral18_new.step` | The three parts in the track frame (muzzle about x 266, z 221) |
| `tube_A.3mf`, `tube_B.3mf`, `spiral_18.3mf`, `tube_plate.3mf` | Print-oriented meshes (single parts and one combined plate) |
| `geo.py` | Shared geometry: path, frames, transition profile family |
| `build_all.py` | Builds the three parts and exports the STEP files |
| `check.py` | Overlap and clearance checks (its roof-thickness formula is stale; use the measured numbers in doc 06 §4e) |
| `export3mf.py` | Orients each part for printing and writes the 3MF files |
| `transition_sections.png` | Cross-sections at s = 30, 47, 65, 82, 100 mm |

The scripts have the original session paths hard-coded (`/home/claude/work`, `/mnt/user-data/uploads/...`); edit them before re-running. Print orientations: tube_A mating face down (lip down), tube_B mating face down, spiral_18 floor levelled. Nothing was opened in a slicer.
