import sys, time, math; sys.path.insert(0,'/home/claude/work')
from geo import *
t0=time.time()
def tick(msg): print('%-34s %5.1fs'%(msg,time.time()-t0),flush=True)
Zv=Vector(0,0,1)
def face_at(s,uv): return Face(poly_wire(s,uv))
def sweep_arc(s0,s1,uv):
    path=Wire([Edge.make_three_point_arc(frame(s0)[0],frame((s0+s1)/2)[0],frame(s1)[0])])
    return Solid.sweep(face_at(s0,uv),path)
o1,c1=prof(1.0)
Pj,Tj,Nj=frame(SJ)
def cyl(P,ax,r,h,off=0.0): return Solid.make_cylinder(r,h,Plane(origin=P+ax*off,z_dir=ax))
def ring(P,ax,r0,r1,h,off=0.0): return cyl(P,ax,r1,h,off).cut(cyl(P,ax,r0,h+2,off-1))
ANG=[math.radians(30+60*k) for k in range(6)]
def bpos(th,r=29.0): return Pj+Y*(r*math.sin(th))+Nj*(r*math.cos(th))

# ================= tube_A =================
Pst,Tst,_=frame(STUB_L)
o0,c0=prof(0.0)
trim=Solid.make_box(400,400,400,Plane(origin=Vector(0,YC-200,-200)))
stub_out=inter(Solid.extrude(face_at(STUB_L,o0),-Tst*(STUB_L+3)),trim)
stub_cav=inter(Solid.extrude(face_at(STUB_L,c0),-Tst*(STUB_L+3)),trim)
NS=14; sts=[STUB_L+70.0*i/NS for i in range(NS+1)]
wo=[];wc=[]
for i,s in enumerate(sts):
    o,c=prof(smooth(i/NS)); wo.append(poly_wire(s,o)); wc.append(poly_wire(s,c))
loft_out=Solid.make_loft(wo,ruled=True); loft_cav=Solid.make_loft(wc,ruled=True)
swA_out=sweep_arc(100.0,SJ,o1); swA_cav=sweep_arc(100.0,SJ+3.0,c1)
flangeA=cyl(Pj,Tj,35,9,-9)
lipA=ring(Pj,Tj,23,25,2.0)
keyA=lbox_w(Pj,Tj,-2,2,24.0,27.0,0,2.0)       # tab on the lip at +N (top); note lbox_w x-dir = Y x T
OUTA=fuse(stub_out,loft_out,swA_out,flangeA,lipA)
OUTA=OUTA.fuse(keyA).clean()
CAVA=fuse(stub_cav,loft_cav,swA_cav)
tubeA=OUTA.cut(CAVA).clean()
tick('tube_A body')
# --- pads, slots, windows, recess on the stub (shear prisms in the x=0 plane) ---
c_=math.cos(a)
def plan_wedge(sgn):
    pts=[Vector(22*c_,YC+sgn*33.6,-5),Vector(30*c_+0.6,YC+sgn*26,-5),Vector(30*c_+0.6,YC+sgn*33.6,-5)]
    return Solid.extrude(Face(Wire.make_polygon(pts,close=True)),Zv*40)
pads=[]
for sg in (1,-1):
    w0,w1=(25.5,33) if sg>0 else (-33,-25.5)
    p=shear_prism(wz_rect(w0,w1,0,15),0,30.0)
    pads.append(p.cut(plan_wedge(sg)))
tubeA=fuse(tubeA,*pads)
cutsA=[]
for sg in (1,-1):
    def R_(w0,w1): return (w0,w1) if sg>0 else (-w1,-w0)
    w=R_(26,30.4); cutsA.append(shear_prism(wz_rect(w[0],w[1],2.4,11.8),-1,22.5))
    w=R_(26,31.4); cutsA.append(shear_prism(wz_rect(w[0],w[1],2.4,11.8),-1,2.2))      # mouth step for the arm root fillet
    w=R_(30.0,34.0); cutsA.append(shear_prism(wz_rect(w[0],w[1],2.6,11.6),13.6,5.6))  # catch window
cutsA.append(shear_prism(wz_rect(-23,23,1.2,4.0),-1,9.0))                             # floor-tongue recess
tubeA=cut(tubeA,*cutsA)
tick('tube_A latch features')
# --- joint holes: counterbore for socket-head M3 on A flange back ---
holesA=[]
for th in ANG:
    p=bpos(th)
    holesA.append(cyl(p,Tj,1.7,12,-10.5))
    holesA.append(cyl(p,Tj,3.1,3.7,-9.5))
tubeA=cut(tubeA,*holesA)
tick('tube_A holes')
print('tube_A valid',tubeA.is_valid,'solids',len(tubeA.solids()),'vol cm3',round(tubeA.volume/1000,2))

# ================= tube_B =================
flangeB=cyl(Pj,Tj,35,9,0)
swB_out=sweep_arc(SJ,SARC_END,o1)
PE,TE,_=frame(SARC_END)
barrel_out=Solid.extrude(face_at(SARC_END,o1),TE*BARREL)
OUTB=fuse(swB_out,barrel_out,flangeB)
swB_cav=sweep_arc(SJ-1.0,SARC_END,c1); barrel_cav=Solid.extrude(face_at(SARC_END,c1),TE*(BARREL+1))
CAVB=fuse(swB_cav,barrel_cav)
tubeB=OUTB.cut(CAVB).clean()
groove=ring(Pj,Tj,22.8,25.2,2.2,-0.01)
notch=lbox_w(Pj,Tj,-2.2,2.2,24.0,27.2,-0.01,2.2)
holesB=[]
Rc=5.8/math.sqrt(3)
for th in ANG:
    p=bpos(th); holesB.append(cyl(p,Tj,1.7,12,-1.0))
    rd=Y*math.sin(th)+Nj*math.cos(th); tg=Y*math.cos(th)-Nj*math.sin(th)
    pts=[p+rd*(Rc*math.cos(math.radians(30+60*j)))+tg*(Rc*math.sin(math.radians(30+60*j))) + Tj*9.0 for j in range(6)]
    hexf=Face(Wire.make_polygon(pts,close=True))
    holesB.append(Solid.extrude(hexf,-Tj*2.8))
tubeB=cut(tubeB,groove,notch,*holesB)
tick('tube_B')
print('tube_B valid',tubeB.is_valid,'solids',len(tubeB.solids()),'vol cm3',round(tubeB.volume/1000,2))

# ================= spiral_18 (reworked low end) =================
sp=import_step('/mnt/user-data/uploads/b3a172b7-spiral_18_reprint.step')
Pc=A0+d0*(-8.0)
Np=Vector(sin_a,0,cos_a)
cutbox=Solid.make_box(400,400,400,Plane(origin=Pc-Y*200-Np*200,x_dir=Y,z_dir=d0))
sp_keep=sp.cut(cutbox).clean()
secs=sp.intersect(Plane(origin=Pc,x_dir=Y,z_dir=d0))
fcs=sorted(secs.faces(),key=lambda f:-f.area)
print('cut face area',round(fcs[0].area,1),'n faces',len(fcs))
blk=Solid.extrude(fcs[0],d0*24.0)
trimx=Solid.make_box(400,400,400,Plane(origin=Vector(-400,YC-200,-200)))     # x <= 0
blk=inter(blk,trimx)
parts=[sp_keep,blk]
for sg in (1,-1):
    def Rw(w0,w1): return (w0,w1) if sg>0 else (-w1,-w0)
    w=Rw(27.3,29.9); parts.append(shear_prism(wz_rect(w[0],w[1],2.9,11.3),0,20.0))
    # barb: plan polygon extruded vertically, intersected with the arm-height prism
    pp=[(13.7,29.5),(13.7,29.9),(14.5,31.3),(15.7,31.3),(20.0,29.9),(20.0,29.5)]
    pts=[Vector(s_*c_,YC+sg*w_,-10) for (s_,w_) in pp]
    barb=Solid.extrude(Face(Wire.make_polygon(pts,close=True)),Zv*60)
    w=Rw(29.0,32.0); env=shear_prism(wz_rect(w[0],w[1],2.9,11.3),0,20.5)
    parts.append(inter(barb,env))
    # root fillets (plan, concave quarter) on both faces of the arm
    for (wf,dirn) in ((29.9,1),(27.3,-1)):
        r=1.0
        arc=[(r+r*math.cos(math.radians(th)), wf+dirn*(r+r*math.sin(math.radians(th)))) for th in range(-90,-181,-15)]
        pl=[(0,wf)]+arc
        pts=[Vector(x_,YC+sg*w_,-10) for (x_,w_) in pl]
        fil=Solid.extrude(Face(Wire.make_polygon(pts,close=True)),Zv*60)
        w=Rw(26.0,33.0); env=shear_prism(wz_rect(w[0],w[1],2.9,11.3),0,3.0)
        parts.append(inter(fil,env))
parts.append(shear_prism(wz_rect(-22.7,22.7,1.3,2.9),0,7.5))     # floor tongue
sp_new=fuse(*parts)
tick('spiral_18 rework')
print('spiral_18 valid',sp_new.is_valid,'solids',len(sp_new.solids()),'vol cm3',round(sp_new.volume/1000,2),'orig',round(sp.volume/1000,2))

import pickle
exp=lambda s,n:export_step(s,'/home/claude/work/'+n)
exp(tubeA,'tubeA.step'); exp(tubeB,'tubeB.step'); exp(sp_new,'spiral18_new.step')
tick('exported steps')
