import numpy as np, shapely as sh
from shapely.affinity import translate
from cad_gear_analysis import gear,x,y,clear
p=np.arange(0,10,.25); s=np.linspace(0,clear,81)
L0=np.array([gear(a) for a in p],object)
U=np.array([[translate(gear(-a,True),x,y+d) for d in s] for a in p],object)
A=sh.area(sh.intersection(L0[:,None],U));print('initial',A.max(),flush=True)
coords=np.array([np.array(g.exterior.coords) for g in L0]); print(coords.shape,flush=True)
idx,jdx=np.where(A>1e-7); c=coords[idx]; u=U[idx,jdx];
def lrot(q):
 t=np.deg2rad(q); ct=np.cos(t)[:,None]; st=np.sin(t)[:,None]; xy=np.stack((c[:,:,0]*ct-c[:,:,1]*st,c[:,:,0]*st+c[:,:,1]*ct),axis=-1);return sh.polygons(xy)
def area(q):return sh.area(sh.intersection(lrot(q),u))
hi=2*np.rad2deg(np.arctan2(y+s[jdx],x)-np.arctan2(y,x))
print('mid bracket max area',area(hi).max(), 'bad',sum(area(hi)>1e-7),flush=True)
lo=np.zeros_like(hi)
for i in range(12):
 mid=(lo+hi)/2; bad=area(mid)>1e-7; lo=np.where(bad,mid,lo);hi=np.where(bad,hi,mid)
R=np.zeros_like(A);R[idx,jdx]=hi
print('rotation min mean max of peak',R.max(1).min(),R.max(1).mean(),R.max(1).max(),'worst phase and s',p[np.unravel_index(R.argmax(),R.shape)[0]],s[np.unravel_index(R.argmax(),R.shape)[1]],flush=True)
lo=np.zeros_like(hi); hi=x/y*s[jdx]
def lateral_area(d): return sh.area(sh.intersection(sh.polygons(c-np.stack([d,np.zeros_like(d)],axis=1)[:,None,:]),u))
print('lateral bracket max',lateral_area(hi).max(), 'bad',sum(lateral_area(hi)>1e-7),flush=True)
for i in range(12):
 mid=(lo+hi)/2; bad=lateral_area(mid)>1e-7;lo=np.where(bad,mid,lo);hi=np.where(bad,hi,mid)
D=np.zeros_like(A);D[idx,jdx]=hi
print('lateral min mean max of peak',D.max(1).min(),D.max(1).mean(),D.max(1).max(),'worst phase and s',p[np.unravel_index(D.argmax(),D.shape)[0]],s[np.unravel_index(D.argmax(),D.shape)[1]],flush=True)
for d in [0,.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.1,1.18]:
 k=np.argmin(abs(s-d)); print(s[k],R[:,k].min(),R[:,k].max(),D[:,k].max(),flush=True)
np.savez(__import__('pathlib').Path(__file__).resolve().parent/'gear_compliance_results.npz',p=p,s=s,R=R,D=D)
