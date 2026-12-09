import sys,math; sys.path.insert(0,'/home/claude/work')
from geo import *
A=import_step('/home/claude/work/tubeA.step'); B=import_step('/home/claude/work/tubeB.step'); S=import_step('/home/claude/work/spiral18_new.step')
def vol(x,y):
    r=x.intersect(y)
    try: return sum(s.volume for s in r.solids())
    except Exception: return -1
print('overlap spiral_new ∩ tube_A  mm3: %.2f'%vol(S,A))
print('overlap tube_A ∩ tube_B      mm3: %.2f'%vol(A,B))
# arm clearance to slot walls: shrink test by inflating arms? use min distance between solids
try:
    print('min distance spiral_new <-> tube_A: %.3f mm'%S.distance_to(A))
except Exception as e: print('dist err',e)
bbA=A.bounding_box(); bbB=B.bounding_box()
print('flange lowest z (A): %.1f   tube_B bbox z %.1f..%.1f'%(bbA.min.Z,bbB.min.Z,bbB.max.Z))
# wall / roof thickness along the transition from the profile family
mins=[]
for i in range(0,29):
    t=i/28; Sx=smooth(t)
    vot=V_WT+(21.99-V_WT)*Sx
    roof=vot-20 if vot>20 else None
    mins.append((round(30+70*t,1),round(roof,2) if roof else 'open'))
print('roof thickness (s, mm):',[m for m in mins if m[1]!='open'][:8])
print('roof closes at s ~',[m[0] for m in mins if m[1]!='open'][0])
