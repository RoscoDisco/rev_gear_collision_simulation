import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, shapely as sh
from shapely.affinity import translate, rotate
from shapely.geometry import Polygon
from matplotlib.patches import Polygon as Patch
import cad_gear_analysis as c
from gear_phase_analysis import profile,rf
P=c.P
D=np.load(P/'cad_gear_collision_data.npz'); p,s,A,pp,ss,B=[D[k] for k in ['p','s','A','pp','ss','B']]; old=np.load(P/'gear_collision_data.npz')['B']
fig,axs=plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
ax=axs[0]; r,a=profile(); xp=r*np.cos(a); yp=r*np.sin(a); ax.plot(yp,xp,'--',lw=1.6,color='#d28a31',label='Ideal involute');v=np.array(c.G.exterior.coords);ang=np.arctan2(v[:,1],v[:,0]);v=v[np.abs(ang)<np.deg2rad(5.1)];ax.plot(v[:,1],v[:,0],color='#2764a0',lw=1.8,label='STL section');ax.set(xlim=(-.8,.8),ylim=(8.3,9.6),xlabel='Tangential coordinate (mm)',ylabel='Radial coordinate (mm)',title='A | Tooth outline comparison');ax.set_aspect('equal');ax.grid(alpha=.2);ax.legend(fontsize=8)
ax=axs[1];ax.plot(pp,old.max(1),color='#d28a31',ls='--',label='Ideal involute');ax.plot(pp,B.max(1),color='#2764a0',label='STL section');ax.set(xlabel='Fixed gear phase (°)',ylabel='Peak overlap area (mm²)',title='B | Correctly phased mounting',xlim=(0,10),ylim=(0,None));ax.grid(alpha=.25);ax.legend();fig.suptitle('CAD vs theoretical tooth geometry',fontweight='bold');fig.savefig(P/'cad_gear_comparison.png',dpi=200);plt.close(fig)
idx=np.unravel_index(B.argmax(),B.shape);ph=pp[idx[0]];d=ss[idx[1]];g1=c.gear(ph,full=True);g2=translate(c.gear(-ph,True,full=True),c.x,c.y+d);inter=g1.intersection(g2)
fig,axs=plt.subplots(1,2,figsize=(10,5.7),layout='constrained')
for ax in axs:
 for g,col in [(g1,'#a1a7b0'),(g2,'#9ebde0')]:ax.add_patch(Patch(np.array(g.exterior.coords),facecolor=col,edgecolor='#334155',linewidth=.8))
 for h in sh.get_parts(inter):
  if h.geom_type=='Polygon':ax.add_patch(Patch(np.array(h.exterior.coords),facecolor='#e62c37',edgecolor='#9e1824',linewidth=.8,zorder=5))
 ax.set_aspect('equal');ax.axis('off')
ax=axs[0];ax.set(xlim=(-12,21),ylim=(-10,26));
for cx,cy in [(0,0),(c.x,c.y+d)]:
 ax.add_patch(plt.Circle((cx,cy),5,facecolor='white',edgecolor='#334155'));ax.plot(cx,cy,'+',color='#334155',ms=8)
ax.plot([0,c.x],[0,c.y+d],'--',color='#b33d42',lw=1);ax.annotate('Mounting',xy=(-9,10),xytext=(-9,19),arrowprops=dict(arrowstyle='-|>',color='#2166b0',lw=2),ha='center',color='#2166b0');ax.set_title('A | CAD profiles, to scale');ax=axs[1];b=inter.bounds;ax.set(xlim=(b[0]-1.1,b[2]+1.1),ylim=(b[1]-1.1,b[3]+1.1));ax.set_title('B | Predicted tooth interference');ax.annotate('',xy=(b[2]+.65,b[3]-.1),xytext=(b[2]+.65,b[3]+.8),arrowprops=dict(arrowstyle='-|>',color='#2166b0',lw=2));ax.text(.5,-.04,'Red: geometric overlap, not deformation',transform=ax.transAxes,ha='center',color='#b31d2a',fontsize=10);fig.suptitle(f'Uploaded CAD • {d:.2f} mm before seating • phase {ph:.1f}°',fontweight='bold');fig.savefig(P/'cad_gear_mounting.png',dpi=220);plt.close(fig)
print('peak parts', [h.area for h in sh.get_parts(inter)])
fig,ax=plt.subplots(figsize=(6,5),layout='constrained');im=ax.imshow(A.max(2).T,origin='lower',extent=(-.125,9.875,-.125,9.875),aspect='equal',cmap='magma');ax.plot([0,10],[10,0],color='cyan',ls='--',lw=1,label='Nominal mesh phase');ax.set(xlim=(0,10),ylim=(0,10),xlabel='Fixed gear phase (°)',ylabel='Moving gear phase (°)',title='CAD-based mounting phase sweep');ax.legend(fontsize=8);fig.colorbar(im,ax=ax,label='Peak overlap area (mm²)');fig.savefig(P/'cad_gear_phase_heatmap.png',dpi=180)
