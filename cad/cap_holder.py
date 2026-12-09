"""Parametric 3D-print holder for the 4700 uF 35 V capacitors (18 mm x 25 mm cans).
Generates cap_holder_10.stl (one bank, 5 x 2) and cap_holder_20.stl (two banks, 5 x 4).
Needs: pip install trimesh manifold3d numpy.  Run: python3 cap_holder.py
CAD only: not printed or fit-tested.
"""
import numpy as np, trimesh
from trimesh import creation as cr
from trimesh.transformations import translation_matrix as T

D_CAN, H_CAN = 18.0, 25.0
CLR = 0.6                   # pocket clearance on diameter
D_POCK = D_CAN + CLR        # 18.6
PITCH = 21.0                # centre to centre inside a bank
BANK_GAP = 27.0             # centre to centre between the two banks
COLS = 5
MARGIN = 7.0
LEAD_HALF = 3.75            # 7.5 mm lead spacing, leads along Y
HOLE_D = 2.0
GROOVE_W, GROOVE_D = 3.4, 2.0
FOOT_H, FLOOR_H, POCK_DEPTH = 7.0, 4.0, 12.0
POST = 12.0
M3 = 3.4

def box(x0, y0, z0, x1, y1, z1):
    b = cr.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b

def cyl(x, y, z0, z1, d, sections=64):
    c = cr.cylinder(radius=d / 2, height=z1 - z0, sections=sections)
    c.apply_translation([x, y, (z0 + z1) / 2])
    return c

def build(banks):
    ys = []
    for b in range(banks):
        base = b * (PITCH + BANK_GAP)
        ys += [base, base + PITCH]
    # plate coordinates: x 0..L, y 0..W
    cx = [MARGIN + D_POCK / 2 + i * PITCH for i in range(COLS)]
    L = cx[-1] + D_POCK / 2 + MARGIN
    cy = [MARGIN + D_POCK / 2 + y for y in ys]
    W = cy[-1] + D_POCK / 2 + MARGIN
    ztop = FOOT_H + FLOOR_H + POCK_DEPTH
    body = box(0, 0, FOOT_H, L, W, ztop)
    cuts = []
    # pockets
    for y in cy:
        for x in cx:
            cuts.append(cyl(x, y, FOOT_H + FLOOR_H, ztop + 1, D_POCK))
    # lead holes and groove lines
    lines = []
    for r, y in enumerate(cy):
        pair_first = (r % 2 == 0)
        # first row of a pair: + leads toward +y ; second row: + leads toward -y
        plus_y = y + LEAD_HALF if pair_first else y - LEAD_HALF
        minus_y = y - LEAD_HALF if pair_first else y + LEAD_HALF
        lines.append(("+", plus_y)); lines.append(("-", minus_y))
        for x in cx:
            for yy in (plus_y, minus_y):
                cuts.append(cyl(x, yy, FOOT_H - 1, FOOT_H + FLOOR_H + 1, HOLE_D, 24))
    for _, yy in lines:
        cuts.append(box(-1, yy - GROOVE_W / 2, FOOT_H - 1, L + 1, yy + GROOVE_W / 2, FOOT_H + GROOVE_D))
    # minus markers: short slot in the top web beside every minus side
    for r, y in enumerate(cy):
        pair_first = (r % 2 == 0)
        out = -1 if pair_first else 1      # direction of the minus side
        yy = y + out * (D_POCK / 2 + 0.9 + 0.6)
        for x in cx:
            cuts.append(box(x - 2.5, yy - 0.6, ztop - 0.8, x + 2.5, yy + 0.6, ztop + 1))
    # mounting posts under the four corners + M3 holes
    posts = []
    for px in (0, L - POST):
        for py in (0, W - POST):
            posts.append(box(px, py, 0, px + POST, py + POST, FOOT_H + 0.01))
    for px in (POST / 2, L - POST / 2):
        for py in (POST / 2, W - POST / 2):
            cuts.append(cyl(px, py, -1, ztop + 1, M3, 32))
    m = trimesh.boolean.union([body] + posts, engine="manifold")
    m = trimesh.boolean.difference([m] + cuts, engine="manifold")
    return m, (L, W, ztop), cx, cy, lines

if __name__ == "__main__":
    for banks, name in ((2, "cap_holder_20.stl"), (1, "cap_holder_10.stl")):
        m, (L, W, H), cx, cy, lines = build(banks)
        m.export(name)
        print(name, "watertight", m.is_watertight, "size", np.round(m.bounding_box.extents, 1), "vol cm3", round(m.volume / 1000, 1),
              "caps", len(cx) * len(cy))
