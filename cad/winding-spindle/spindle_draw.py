import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, Circle, Polygon
fig=plt.figure(figsize=(15,12)); gs=fig.add_gridspec(2,2,height_ratios=[1.0,1.0],hspace=.18,wspace=.12)
ax=fig.add_subplot(gs[0,:]); ax.set_aspect('equal')
def R(x0,x1,y0,y1,fc,hatch='////',ec='k',lw=1,ls='-',z=2):
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=fc,ec=ec,lw=lw,hatch=hatch,ls=ls,zorder=z))
PET='#cfe3f4'; SH='#e3d6f2'; STL='#bbb'
# fixed cheek + drum (one print), shank, loose cheek
for s in(1,-1):
    R(5,11,s*33 if s>0 else -33, s*0+0,PET) if False else None
# fixed cheek (x5..11? use 5..10 as proposed) with central hole Ø? solid
R(5,10,-33,33,PET)
for s in(1,-1):
    R(10,30.4,s*19 if s>0 else -22, s*22 if s>0 else -19,PET)      # drum shell 19..22
R(0,5,-18,18,SH)                      # shank flange
R(-40,0,-4,4,SH)                      # hex shank (8 AF across flats, flats up/down)
# loose cheek 5 thick with spigot
R(30.4,35.4,-33,33,PET)
for s in(1,-1):
    y0,y1=(13.8,18.8) if s>0 else (-18.8,-13.8)
    R(24.4,30.4,y0,y1,PET)
# nut pockets (white), screw holes
for s in(1,-1):
    yc=16.4*s
    ax.add_patch(Rectangle((5,yc-3.0),2.4,6.0,fc='w',ec='k',lw=.8,zorder=3))          # loose-cheek nut pocket (opens to back)
    ax.add_patch(Rectangle((7.6,s*9-3.0),2.4,6.0,fc='w',ec='k',lw=.8,zorder=3))      # shank-screw nut pocket (opens to drum)
    ax.add_patch(Rectangle((3.2,s*9-3.1),1.8,6.2,fc='w',ec='none',zorder=3)) if False else None
# stainless nuts
for s in(1,-1):
    ax.add_patch(Rectangle((5.1,16.4*s-2.75),2.2,5.5,fc='#555',ec='k',lw=.6,zorder=4))
    ax.add_patch(Rectangle((7.7,9*s-2.75),2.2,5.5,fc='#555',ec='k',lw=.6,zorder=4))
# screws: loose-cheek M3x30: head underside x=35.4, tip x=5.4 ; head 3 high Ø5.5
for s in(1,-1):
    yc=16.4*s
    ax.add_patch(Rectangle((5.4,yc-1.5),30.0,3.0,fc=STL,ec='k',lw=.8,zorder=5))
    ax.add_patch(Rectangle((35.4,yc-2.75),3.0,5.5,fc=STL,ec='k',lw=.8,zorder=5))
    # shank M3x10 screws at r=9: head sunk in flange back face (x0..3.2), length 10 from x=3.2
    ax.add_patch(Rectangle((3.2,9*s-1.5),10.0,3.0,fc=STL,ec='k',lw=.8,zorder=5))
    ax.add_patch(Rectangle((0,9*s-2.75),3.2,5.5,fc=STL,ec='k',lw=.8,zorder=5))
# coil envelope (guess)
ax.add_patch(Rectangle((10,22),20.4,5.6,fc='none',ec='#c0392b',lw=1.4,ls='--',zorder=6))
ax.add_patch(Rectangle((10,-27.6),20.4,5.6,fc='none',ec='#c0392b',lw=1.4,ls='--',zorder=6))
ax.text(20.2,28.6,'coil envelope (guess): 20.4 wide, ~55 OD, 8 layers max',color='#c0392b',ha='center',fontsize=9)
ax.axhline(0,color='k',lw=.5,ls='-.',zorder=1); 
def dim(x0,x1,y,txt,dy=1.2):
    ax.annotate('',(x0,y),(x1,y),arrowprops=dict(arrowstyle='<->',lw=.8)); ax.text((x0+x1)/2,y+dy,txt,ha='center',fontsize=8.5)
def vdim(x,y0,y1,txt,dx=1.0,ha='left'):
    ax.annotate('',(x,y0),(x,y1),arrowprops=dict(arrowstyle='<->',lw=.8)); ax.text(x+dx,(y0+y1)/2,txt,va='center',ha=ha,fontsize=8.5)
dim(-40,0,7,'hex shank 8 AF x 40 (chuck end)',1.0)
dim(0,5,20.5,'5',0.8); dim(5,10,36,'fixed cheek 5',0.8); dim(10,30.4,36,'drum width 20.4',0.8); dim(30.4,35.4,36,'loose cheek 5',0.8)
dim(24.4,30.4,-0.5+34.0,'',0.0) if False else None
vdim(40.5,0,33,'cheek R33 (Ø66)',dx=1); vdim(45.5,0,22,'drum R22 (OD 44, ID 38)',dx=1)
ax.text(0,24.5,'flange 36 sq',fontsize=8,ha='center')
ax.text(27.4,10.5,'spigot 6',fontsize=8,ha='center')
ax.text(-47,50.5,'SECTION through the axis (upper half; the part is symmetric)',fontsize=10.5,va='top',weight='bold')
ax.text(-47,46.8,'blue = PETG cut (fixed cheek+drum, loose cheek), lilac = shank+flange (separate print), grey = M3 screws, dark = stainless nuts',fontsize=8.5,va='top')
ax.text(-47,43.4,'6x M3x30 (loose cheek, on Ø32.8) screw into nuts in the fixed cheek. 4x M3x10 (shank flange, on Ø18) screw into nuts opening into the drum.',fontsize=8.5,va='top')
ax.set_xlim(-48,52); ax.set_ylim(-3,52); ax.axis('off')
# end views
def endview(a,title,loose):
    a.set_aspect('equal'); a.set_title(title,fontsize=10)
    a.add_patch(Circle((0,0),33,fc=PET,ec='k')); 
    a.add_patch(Circle((0,0),22,fc='none',ec='k',ls='--',lw=.8))
    if loose:
        for k in range(6):
            t=np.radians(30+60*k); x,y=16.4*np.cos(t),16.4*np.sin(t)
            a.add_patch(Circle((x,y),2.75,fc=STL,ec='k')); a.add_patch(Circle((x,y),1.5,fc='none',ec='k',lw=.6))
        for sgn in(1,-1): a.add_patch(Rectangle((-1.5,sgn*33-1.2),3,2.4,fc='w',ec='k')) if False else None
        # rim notches for the lead wires
        for ang in(90,270):
            t=np.radians(ang); a.add_patch(Rectangle((32*np.cos(t)-1.2,32*np.sin(t)-1.2),2.4,2.4,fc='w',ec='k'))
        a.text(0,-37,'FRONT (from loose-cheek side): 6x M3 heads on Ø32.8, rim lead notches',ha='center',fontsize=8.5)
    else:
        a.add_patch(Rectangle((-18,-18),36,36,fc=SH,ec='k'))
        for k in range(6):
            t=np.radians(30+60*k); x,y=16.4*np.cos(t),16.4*np.sin(t)
            a.add_patch(Circle((x,y),3.0,fc='none',ec='#555',ls=':',lw=.8))
        for t in (0,90,180,270):
            x,y=9*np.cos(np.radians(t)),9*np.sin(np.radians(t)); a.add_patch(Circle((x,y),2.75,fc=STL,ec='k'))
        hx=[(4.62*np.cos(np.radians(60*k+30)),4.62*np.sin(np.radians(60*k+30))) for k in range(6)]
        a.add_patch(Polygon(hx,fc='#b79ad6',ec='k'))
        a.add_patch(Circle((24,0),0.6,fc='k')) 
        a.text(0,-37,'BACK (chuck side): 36 sq flange, 4x M3 on Ø18, hex 8 AF; dotted = nut pockets under flange',ha='center',fontsize=8.5)
        a.text(25.5,2.5,'lead\nhole Ø1.2',fontsize=7.5)
    a.set_xlim(-40,40); a.set_ylim(-42,40); a.axis('off')
endview(fig.add_subplot(gs[1,0]),'End view A',True); endview(fig.add_subplot(gs[1,1]),'End view B',False)
plt.savefig('spindle_section.png',dpi=105,bbox_inches='tight')
