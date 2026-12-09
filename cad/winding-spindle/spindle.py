import math
from build123d import *
def hexpocket(r_pos,ang,z0,z1,af=5.8):
    R=af/math.sqrt(3)
    x,y=r_pos*math.cos(math.radians(ang)),r_pos*math.sin(math.radians(ang))
    with BuildPart() as p:
        with BuildSketch(Plane.XY.offset(z0)):
            with Locations((x,y)):
                RegularPolygon(R,6,rotation=ang+30)
        extrude(amount=z1-z0)
    return p.part
def hole(r_pos,ang,z0,z1,d=3.4):
    x,y=r_pos*math.cos(math.radians(ang)),r_pos*math.sin(math.radians(ang))
    return Pos(x,y,z0)*Cylinder(d/2,z1-z0,align=(Align.CENTER,Align.CENTER,Align.MIN))
def notch(ang,z0,z1):
    return Rot(0,0,ang)*Pos(31.5,0,z0)*Box(3.2,2.4,z1-z0,align=(Align.CENTER,Align.CENTER,Align.MIN))
# ---------- fixed cheek + drum (back face z=0, drum up)
fx=Cylinder(33,5,align=(Align.CENTER,Align.CENTER,Align.MIN))
shell=Pos(0,0,5)*(Cylinder(22,20.4,align=(Align.CENTER,Align.CENTER,Align.MIN))-Cylinder(19,20.4,align=(Align.CENTER,Align.CENTER,Align.MIN)))
fx=fx+shell
for k in range(6):
    a=30+60*k
    fx=fx-hexpocket(16.4,a,-0.01,2.4)-hole(16.4,a,2.3,5.1)
for a in (0,90,180,270):
    fx=fx-hexpocket(9,a,2.6,5.1)-hole(9,a,-0.1,2.7)
fx=fx-hole(24,0,-0.1,5.1,1.2)-notch(90,-0.1,5.1)-notch(270,-0.1,5.1)
fx=fx.solids()[0] if len(fx.solids())==1 else fx
# ---------- loose cheek (inner face z=0 flat on bed? print: outer face down, spigot up)
lc=Cylinder(33,5,align=(Align.CENTER,Align.CENTER,Align.MIN))
ring=Pos(0,0,5)*(Cylinder(18.8,6,align=(Align.CENTER,Align.CENTER,Align.MIN))-Cylinder(13.8,6,align=(Align.CENTER,Align.CENTER,Align.MIN)))
lc=lc+ring
for k in range(6): lc=lc-hole(16.4,30+60*k,-0.1,11.2)
lc=lc-notch(90,-0.1,5.1)-notch(270,-0.1,5.1)
# ---------- shank (flange down on bed, hex up) flange z0..5, hex z5..45
fl=Box(36,36,5,align=(Align.CENTER,Align.CENTER,Align.MIN))
with BuildPart() as hx:
    with BuildSketch(Plane.XY.offset(4.9)):
        RegularPolygon(8/math.sqrt(3),6)
    extrude(amount=40.1)
sh=fl+hx.part
# counterbores for shank screws on the flange face towards the hex (z=5): head sunk 3.2
for a in (0,90,180,270):
    x,y=9*math.cos(math.radians(a)),9*math.sin(math.radians(a))
    sh=sh-hole(9,a,-0.1,5.1)-(Pos(x,y,1.8)*Cylinder(3.1,3.3,align=(Align.CENTER,Align.CENTER,Align.MIN)))
# chamfer root of hex? (none)
parts={'spindle_fixed_cheek_drum':fx,'spindle_loose_cheek':lc,'spindle_shank':sh}
for n,p in parts.items():
    s=p.solids(); print(n,'solids',len(s),'valid',p.is_valid,'vol %.1f cm3'%(p.volume/1000),'bbox',[round(v,1) for v in (p.bounding_box().size.X,p.bounding_box().size.Y,p.bounding_box().size.Z)])
# fit check: assemble (in print frames re-map) – fixed z0..25.4 drum; loose placed flipped on drum end
loose_asm=Pos(0,0,25.4+5)*Rot(180,0,0)*lc      # spigot down into drum, outer face up
print('loose ∩ fixed overlap:',(loose_asm.intersect(fx).volume if loose_asm.intersect(fx) else 0))
shank_asm=Pos(0,0,0)*Rot(180,0,0)*sh           # flange face z=-5..0? mirror about z=0
print('shank ∩ fixed overlap:',(shank_asm.intersect(fx).volume if shank_asm.intersect(fx) else 0))
# plate
plate=[]
for (n,p),(x,y) in zip(parts.items(),[(85,60),(175,60),(255,60)]):
    bb=p.bounding_box(); q=Pos(x-bb.center().X,y-bb.center().Y,-bb.min.Z)*p
    export_step(q,n+'.step'); m=Mesher(); m.add_shape(q,part_number=n); m.write(n+'.3mf'); plate.append((n,q))
m=Mesher()
for n,q in plate: m.add_shape(q,part_number=n)
m.write('spindle_plate.3mf'); export_step(Compound([q for _,q in plate]),'spindle_plate.step'); print('exported')
