import numpy as np
import shapely as sh
from shapely.geometry import Polygon
from shapely.affinity import translate
from pathlib import Path
from math import pi
OUT=Path(__file__).resolve().parent
z=36;m=.5;r=m*z/2;ra=r+m;rf=r-1.25*m;alpha=np.deg2rad(20);rb=r*np.cos(alpha);a=2*r;x=10.;y=np.sqrt(a*a-x*x);phi=np.arctan2(y,x);pitch=2*pi/z;clear=np.sqrt((2*ra)**2-x*x)-y
inv=lambda t:np.tan(t)-t
def profile(j=0):
    radii=np.linspace(rb,ra,28); ang=pi/(2*z)+inv(alpha)-inv(np.arccos(rb/radii))-j/(4*r)
    R=np.r_[rf,radii,np.full(9,ra),radii[::-1],rf]; A=np.r_[-ang[0],-ang,np.linspace(-ang[-1],ang[-1],9),ang[::-1],ang[0]]
    return R,A

def geom(phase,upper=False,j=0,full=False):
    R,A=profile(j)
    cs=phi+(pi+pitch/2 if upper else 0)+np.deg2rad(phase)+(np.arange(-18,18) if full else np.arange(-4,5))*pitch
    pts=[]
    for k,c in enumerate(cs):
        pts.extend(zip(R*np.cos(A+c),R*np.sin(A+c)))
        if k<len(cs)-1 or full:
            arc=np.linspace(c+A[-1],c+pitch+A[0],6)[1:-1];pts.extend(zip(rf*np.cos(arc),rf*np.sin(arc)))
    if not full:pts.append((0,0))
    return Polygon(pts)

def run(j=0,n=40,ns=61):
    phase=np.arange(n)*10/n;s=np.linspace(0,clear,ns)
    lower=np.array([geom(p,j=j) for p in phase],object)
    upper=np.array([[translate(geom(q,True,j),x,y+d) for d in s] for q in phase],object)
    A=sh.area(sh.intersection(lower[:,None,None],upper[None,:,:]))
    return phase,s,A

def aligned(j=0,n=100,ns=121):
    phase=np.arange(n)*10/n;s=np.linspace(0,clear,ns)
    lower=np.array([geom(p,j=j) for p in phase],object)
    upper=np.array([[translate(geom(-p,True,j),x,y+d) for d in s] for p in phase],object)
    I=sh.intersection(lower[:,None],upper);A=sh.area(I)
    return phase,s,A,I

if __name__=='__main__':
 import time
 t=time.time(); p,s,A=run(); print('grid',A.shape,'secs',time.time()-t,flush=True)
 tol=1e-5
 print('clear',clear,'y',y,'theta',np.degrees(np.arcsin(x/a)), 'max',A.max(), 'min max',A.max(2).min(), 'final min',A[:,:,0].min(), 'final max',A[:,:,0].max(),'clear grid',np.sum(A.max(2)<=tol),flush=True)
 for j in [0,.025,.05,.1,.15,.2,.25,.3,.4]:
    pp,ss,B,I=aligned(j,100,121);maxi=B.max(1); mask=B>tol; first=np.max(np.where(mask,ss[None,:],0),axis=1); idx=np.argmax(maxi); mn=np.argmin(maxi)
    print('j',j,'max min/mean/max',min(maxi),np.mean(maxi),max(maxi),'final max',B[:,0].max(),'free',sum(maxi<=tol),'first min/max',first.min(),first.max(),'worst phase',pp[idx],'speak',ss[B[idx].argmax()],'best phase',pp[mn],flush=True)
    if j==0: np.savez(OUT/'gear_collision_data.npz',p=p,s=s,A=A,pp=pp,ss=ss,B=B); print('parts',max(sh.get_num_geometries(I).ravel()),flush=True)
 print('total seconds',time.time()-t,flush=True)
