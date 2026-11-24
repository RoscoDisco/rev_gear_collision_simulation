import numpy as np, shapely as sh
from shapely.affinity import translate
from cad_gear_analysis import gear,x,y,clear
p=np.arange(0,10,.1);s=np.linspace(0,clear,201)
U=np.array([[translate(gear(-a,True),x,y+d) for d in s] for a in p],object)
L=np.array([gear(a) for a in p],object); c=np.array([g.exterior.coords for g in L]);
for name,q in [('rotation',np.minimum(1.25,1.8*s)),('rotation2',np.minimum(1.3,2.0*s)),('lateral',np.minimum(.2,.27*s)),('lateral2',np.minimum(.25,.3*s))]:
 if name.startswith('rotation'):
  t=np.deg2rad(q)[None,:,None];ct=np.cos(t);st=np.sin(t);X=c[:,None,:,0];Y=c[:,None,:,1];xy=np.stack((X*ct-Y*st,X*st+Y*ct),axis=-1)
 else: xy=c[:,None,:,:]-np.stack([q,np.zeros_like(q)],axis=1)[None,:,None,:]
 A=sh.area(sh.intersection(sh.polygons(xy),U));print(name,'max',A.max(),'count',sum(A.ravel()>1e-7),'worst',np.unravel_index(A.argmax(),A.shape),flush=True)
