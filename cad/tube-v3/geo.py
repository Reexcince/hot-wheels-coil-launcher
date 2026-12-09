"""Shared geometry for the v3 tube redesign. Units mm. Track coordinates as in tubes_v2 / spiral_18 STEP."""
import math
from build123d import *

a = math.radians(18.53)            # entry descent angle (table)
R = 110.0                          # arc radius (table)
YC = -120.0                        # plane of the tube / track centre line
A0 = Vector(0, YC, 23.0)           # axis at stub start (table: 3 floor + 20)
d0 = Vector(math.cos(a), 0, -math.sin(a))
Y = Vector(0, 1, 0)
S1 = 60.0                          # straight length (incl. 30 mm stub)
TH = math.radians(65)              # barrel angle
LARC = R * (TH + a)                # arc length (~160.4)
SJ = S1 + LARC / 2                 # joint (half the turn)
SARC_END = S1 + LARC
BARREL = 176.0
cos_a, sin_a = math.cos(a), math.sin(a)

# perpendicular-section offsets at the stub (axis = 0): vertical gaps times cos(a)
V_FT = -20 * cos_a                 # floor top
V_FB = -23 * cos_a                 # floor bottom
V_WT = -8 * cos_a                  # wall top (floor top + 12 vertical)
W_OUT, W_IN = 26.0, 23.0           # stub half widths outer / inner
R_OD, R_ID = 22.0, 20.0
STUB_L = 30.0


def phi(s):
    if s <= S1: return -a
    return min(-a + (s - S1) / R, TH)


def frame(s):
    ph = phi(s)
    P1 = A0 + d0 * S1
    if s <= S1:
        P = A0 + d0 * s
    elif s <= SARC_END:
        P = Vector(P1.X + R * (math.sin(ph) - math.sin(-a)), YC, P1.Z + R * (math.cos(-a) - math.cos(ph)))
    else:
        Pe = Vector(P1.X + R * (math.sin(TH) - math.sin(-a)), YC, P1.Z + R * (math.cos(-a) - math.cos(TH)))
        P = Pe + Vector(math.cos(TH), 0, math.sin(TH)) * (s - SARC_END)
    T = Vector(math.cos(ph), 0, math.sin(ph))
    N = Vector(-math.sin(ph), 0, math.cos(ph))
    return P, T, N


def to3(s, uv):
    P, T, N = frame(s)
    return [P + Y * u + N * v for (u, v) in uv]


def poly_wire(s, uv):
    return Wire.make_polygon(to3(s, uv), close=True)


def smooth(t): return (1 - math.cos(math.pi * t)) / 2


def _sgn(x): return 1.0 if x >= 0 else -1.0


def prof(S, No=64, Nc=64):
    """(outer_uv, cavity_uv) polylines at morph S: 0 = U-channel stub section, 1 = round tube."""
    n = 2 + 198 * (1 - S) ** 4
    ai = 23 - 3 * S; ao = 26 - 4 * S; bi = 20.0
    bo = -V_FB + (22 + V_FB) * S
    vfl = V_FT + (-19.99 - V_FT) * S
    vot = V_WT + (21.99 - V_WT) * S ** 0.6
    def pt(al, a_, b_):
        c, s_ = math.cos(al), math.sin(al)
        return (a_ * _sgn(c) * abs(c) ** (2 / n), b_ * _sgn(s_) * abs(s_) ** (2 / n))
    def alv(v, b_):
        s_ = _sgn(v) * (abs(v) / b_) ** (n / 2)
        return math.asin(max(-1, min(1, s_)))
    ar = alv(vot, bo); al_ = -math.pi - ar
    outer = [pt(ar + (al_ - ar) * k / (No - 1), ao, bo) for k in range(No)]
    br = alv(vfl, bi)
    cav = [pt(br + (math.pi - 2 * br) * k / (Nc - 1), ai, bi) for k in range(Nc)]
    uR = ao * max(0.0, 1 - (abs(vot) / bo) ** n) ** (1 / n)
    outer[0] = (uR, vot); outer[-1] = (-uR, vot)
    uc = ai * max(0.0, 1 - (abs(vfl) / bi) ** n) ** (1 / n)
    cav[0] = (uc, vfl); cav[-1] = (-uc, vfl)
    return outer, cav


def lbox_w(P, ax, x0, x1, y0, y1, z0, z1):
    xd = Y.cross(ax)
    return Solid.make_box(x1 - x0, y1 - y0, z1 - z0, Plane(origin=P + xd * x0 + Y * y0 + ax * z0, x_dir=xd, z_dir=ax))


def fuse(*ss):
    r = ss[0]
    for s in ss[1:]: r = r.fuse(s)
    return r.clean()


def cut(a_, *bs):
    for b in bs: a_ = a_.cut(b)
    return a_.clean()


# ---- helpers in the vertical plane x = 0 (track end plane); sheared along d0 like the original stub ----
PX0 = Plane(origin=Vector(0, YC, 0), x_dir=Vector(0, 1, 0), z_dir=Vector(1, 0, 0))   # local x = w (along Y), local y = global z


def wz_face(poly):
    return Face(Wire.make_polygon([Vector(0, YC + w, z) for (w, z) in poly], close=True))


def shear_prism(poly_wz, s0, L):
    """prism of a (w,z) polygon defined in plane x=0, started at path distance s0, running L along d0"""
    f = wz_face(poly_wz)
    sol = Solid.extrude(f, d0 * L)
    return sol.moved(Location(d0 * s0))


def wz_rect(w0, w1, z0, z1): return [(w0, z0), (w1, z0), (w1, z1), (w0, z1)]


def inter(a_, b_):
    r = a_.intersect(b_)
    if isinstance(r, ShapeList):
        sl = r.solids()
        return sl[0] if len(sl) == 1 else Compound(list(r))
    return r
