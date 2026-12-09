import sys,math; sys.path.insert(0,'/home/claude/work')
import numpy as np
from geo import *
from build123d import Mesher, Location, Pos, Rot
from OCP.gp import gp_Trsf, gp_Mat, gp_XYZ
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
def xf(shape,M,t):
    T=gp_Trsf(); T.SetValues(*[M[i][j] for i in range(3) for j in range(3)][0:3],t[0],*M[1],t[1],*M[2],t[2]) if False else None
    T=gp_Trsf()
    T.SetValues(M[0][0],M[0][1],M[0][2],t[0], M[1][0],M[1][1],M[1][2],t[1], M[2][0],M[2][1],M[2][2],t[2])
    return type(shape)(BRepBuilderAPI_Transform(shape.wrapped,T,True).Shape())
def rot_to(u,v):
    u=np.array(u)/np.linalg.norm(u); v=np.array(v)/np.linalg.norm(v)
    c=u@v; k=np.cross(u,v); s=np.linalg.norm(k)
    if s<1e-9: return np.eye(3) if c>0 else np.diag([1,-1,-1])
    k/=s; K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    return np.eye(3)+s*K+(1-c)*K@K
P,T,N=frame(SJ)
T=np.array([T.X,T.Y,T.Z]); 
def orient(shape,up):
    M=rot_to(T,up) if up is not None else np.eye(3)
    s=xf(shape,M,(0,0,0)); return s
A=import_step('tubeA.step'); B=import_step('tubeB.step'); S=import_step('spiral18_new.step')
A2=orient(A,(0,0,-1)*1 and (0,0,-1))   # A body is on the -T side: mating face (+T) down -> body up
B2=orient(B,(0,0,1))                   # B body on +T side: mating face (-T) down -> T up
# swap: A needs +T -> -Z
placed={}
def land(sh,x,y):
    bb=sh.bounding_box(); return xf(sh,np.eye(3),(x-bb.min.X,y-bb.min.Y,-bb.min.Z))
S2=xf(S,rot_to((d0.X,d0.Y,d0.Z),(1,0,0)),(0,0,0))
tB=land(B2,60,40); tA=land(A2,60,130); sp=land(S2,60,220)
for nm,sh in(('tube_A',tA),('tube_B',tB),('spiral_18',sp)):
    bb=sh.bounding_box(); print(nm,'size %.1f x %.1f x %.1f'%(bb.size.X,bb.size.Y,bb.size.Z),'vol %.1f cm3'%(sh.volume/1000),'valid',sh.is_valid)
    # lean of the tube axis from vertical
    m=Mesher(); m.add_shape(sh,part_number=nm); m.write(f'{nm}.3mf'); export_step(sh,f'{nm}_print.step')
m=Mesher()
for nm,sh in(('tube_A',tA),('tube_B',tB),('spiral_18',sp)): m.add_shape(sh,part_number=nm)
m.write('tube_plate.3mf'); print('done')
