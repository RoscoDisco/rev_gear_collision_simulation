import gear_phase_analysis as g
import numpy as np, shapely as sh
from shapely.affinity import translate
for j in [.05,.1,.15,.2,.25,.3]:
 p=np.arange(40)/4;s=np.linspace(0,g.clear,81);lo=np.array([g.geom(a,j=j) for a in p],object); b=np.degrees(j/(2*g.r))*.99
 hi=np.array([[translate(g.geom(-a+b,True,j),g.x,g.y+d) for d in s] for a in p],object)
 A=sh.area(sh.intersection(lo[:,None],hi));print(j,b,A.max(1).min(),A.max(),A[:,0].max(),np.sum(A.max(1)<=1e-5),flush=True)
# check thresholded max number of distinct overlap regions for correctly phased case
p,s,A,I=g.aligned(0,40,81);parts=sh.get_parts(I.ravel(),return_index=True);counts=np.bincount(parts[1],weights=(sh.area(parts[0])>1e-5),minlength=I.size).reshape(I.shape);print('counts',counts.max(),np.unique(counts,return_counts=True),flush=True)
