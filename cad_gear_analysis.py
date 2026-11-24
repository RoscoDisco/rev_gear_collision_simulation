import numpy as np, trimesh, shapely as sh, time
from shapely.geometry import Polygon, box
from shapely.affinity import rotate, translate
from pathlib import Path
import gear_phase_analysis as old
P=Path(__file__).resolve().parent; m=trimesh.load(P/'GEFBG0.5-36-2-10-W7-H14.stl');m.apply_scale(1000)
s=m.section(plane_origin=[0,-1,0],plane_normal=[0,1,0]); outline=max(s.discrete,key=len)[:,[0,2]]; G=Polygon(outline).simplify(1e-6)
sector=G.intersection(box(5,-12,12,12)); x,y,clear=old.x,old.y,old.clear; phi=np.degrees(old.phi)
def gear(p,upper=False,full=False):
    return rotate(G if full else sector, phi+(185 if upper else 0)+p, origin=(0,0))
def evaluate(p,q,s):
    L=np.array([gear(a) for a in p],object)
    U=np.array([[translate(gear(b,True),x,y+d) for d in s] for b in q],object)
    return sh.area(sh.intersection(L[:,None,None],U[None,:,:]))
def aligned(p,s,bias=0):
    L=np.array([gear(a) for a in p],object)
    U=np.array([[translate(gear(-a+bias,True),x,y+d) for d in s] for a in p],object)
    I=sh.intersection(L[:,None],U);return sh.area(I),I
if __name__=='__main__':
 t=time.time();p=np.arange(40)*.25;s=np.linspace(0,clear,61);A=evaluate(p,p,s);print('grid',time.time()-t,A.shape,'min max',A.max(2).min(),A.max(),'free',np.sum(A.max(2)<=1e-5),'final clear',np.sum(A[:,:,0]<=1e-5),flush=True)
 pp=np.arange(100)*.1;ss=np.linspace(0,clear,121); B,I=aligned(pp,ss); mx=B.max(1);first=np.max(np.where(B>1e-5,ss,0),axis=1);i,k=np.unravel_index(B.argmax(),B.shape);print('aligned',mx.min(),mx.mean(),mx.max(),'final',B[:,0].min(),B[:,0].max(),'final clear',sum(B[:,0]<=1e-5),'path clear',sum(mx<=1e-5),'first',first.min(),first.max(),'worst',pp[i],ss[k], 'parts', max(sum(g.area>1e-5 for g in sh.get_parts(v)) for v in I.ravel()),flush=True)
 ang=np.linspace(0,5,20001)
 from shapely import contains_xy
 for rr in [8.5,8.6,8.75,9,9.25,9.45,9.49]:
  inside=contains_xy(G,rr*np.cos(np.deg2rad(ang)),rr*np.sin(np.deg2rad(ang))); aa=ang[np.where(inside)[0][-1]]; theory=np.degrees(np.pi/72+old.inv(old.alpha)-old.inv(np.arccos(old.rb/rr))); print('radius angle CAD theory delta',rr,aa,theory,aa-theory,flush=True)
 np.savez(P/'cad_gear_collision_data.npz',p=p,s=s,A=A,pp=pp,ss=ss,B=B,outline=outline)
 print('total',time.time()-t,flush=True)
