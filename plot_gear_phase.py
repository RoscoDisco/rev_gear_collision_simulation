import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from shapely.affinity import translate
import shapely as sh
from gear_phase_analysis import *
from matplotlib.patches import Polygon as Patch
D=np.load(OUT/'gear_collision_data.npz');p,s,A,pp,ss,B=[D[k] for k in ['p','s','A','pp','ss','B']]
fig,axs=plt.subplots(1,2,figsize=(12,5),layout='constrained')
ax=axs[0];im=ax.imshow(A.max(2).T,origin='lower',extent=(-.125,9.875,-.125,9.875),aspect='equal',cmap='magma',interpolation='nearest');ax.plot([0,10],[10,0],color='cyan',lw=1.6,ls='--',label='Correct final phase');ax.set(xlim=(0,10),ylim=(0,10),xlabel='Fixed gear phase (°)',ylabel='Moving gear phase (°)',title='A  |  Arbitrary initial angles');ax.legend(loc='upper right',fontsize=8);fig.colorbar(im,ax=ax,label='Peak overlap area (mm²)',shrink=.85)
ax=axs[1];im=ax.pcolormesh(ss,pp,B,shading='auto',cmap='magma');ax.set(xlabel='Distance before seating (mm)',ylabel='Fixed gear phase (°)',title='B  |  Correctly phased gears',xlim=(clear,0),ylim=(0,10));fig.colorbar(im,ax=ax,label='Overlap area (mm²)',shrink=.85);ax.text(.02,-.16,'Mounting progresses left to right →',transform=ax.transAxes,fontsize=9)
fig.suptitle('36-tooth spur gears • 10 mm lateral offset • fixed rotation • zero backlash',fontsize=14,fontweight='bold')
fig.savefig(OUT/'gear_phase_heatmaps.png',dpi=200);plt.close(fig)
idx=np.unravel_index(B.argmax(),B.shape);ph=pp[idx[0]];d=ss[idx[1]];g1=geom(ph,full=True);g2=translate(geom(-ph,True,full=True),x,y+d);inter=g1.intersection(g2)
fig,axs=plt.subplots(1,2,figsize=(10,5.7),layout='constrained',gridspec_kw={'width_ratios':[1,1]})
for ax in axs:
 for g,col in [(g1,'#a1a7b0'),(g2,'#9ebde0')]:
  ax.add_patch(Patch(np.array(g.exterior.coords),facecolor=col,edgecolor='#334155',linewidth=.9));
 for h in sh.get_parts(inter):
  if h.geom_type=='Polygon':ax.add_patch(Patch(np.array(h.exterior.coords),facecolor='#e62c37',edgecolor='#9e1824',linewidth=1.0,zorder=5))
 ax.set_aspect('equal');ax.axis('off')
ax=axs[0];ax.set(xlim=(-12,21),ylim=(-10,26));
for cx,cy in [(0,0),(x,y+d)]:
 ax.add_patch(plt.Circle((cx,cy),2.4,color='white',ec='#334155'));ax.plot(cx,cy,'+',color='#334155',ms=8)
ax.plot([0,x],[0,y+d],'--',color='#b33d42',lw=1);ax.annotate('Mounting',xy=(-9,10),xytext=(-9,19),arrowprops=dict(arrowstyle='-|>',color='#2166b0',lw=2),ha='center',color='#2166b0');ax.set_title('A  |  Gear geometry')
ax=axs[1];bounds=inter.bounds;ax.set(xlim=(bounds[0]-1.25,bounds[2]+1.25),ylim=(bounds[1]-1.25,bounds[3]+1.25));ax.set_title('B  |  Tooth interference');ax.annotate('',xy=(bounds[2]+.7,bounds[3]+.05),xytext=(bounds[2]+.7,bounds[3]+1),arrowprops=dict(arrowstyle='-|>',color='#2166b0',lw=2));ax.text(.5,-.04,'Red: predicted geometric overlap',transform=ax.transAxes,ha='center',color='#b31d2a',fontsize=10)
fig.suptitle(f'Correctly phased gears • {d:.2f} mm before seating',fontsize=14,fontweight='bold');fig.savefig(OUT/'gear_mounting_collision_detail.png',dpi=220);plt.close(fig)
print('peak',ph,d,'parts',[(h.area) for h in sh.get_parts(inter)])
print('best arbitrary',np.unravel_index(A.max(2).argmin(),A.max(2).shape), 'final matched',np.sum(A[:,:,0]<=1e-5))
