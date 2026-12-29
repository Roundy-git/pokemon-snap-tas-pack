from vs import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
class Gr(C.Structure): _fields_=[('h',fl),('n',fl*3),('t',it)]
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}; GONE={0xff00,0xff4c19,0x19ff,0x7f66,0x337fb2,0x4ccccc,0xff0000}
xs=np.arange(-3800,2300,20); zs=np.arange(1000,4400,20); H=np.zeros((len(zs),len(xs))); B=np.zeros_like(H); g=Gr()
for i,z in enumerate(zs):
    for j,x in enumerate(xs): L.ground(co.c,3,fl(x+2500),fl(z-2000),C.byref(g)); H[i,j]=g.h; B[i,j]=2 if g.t in GONE else 1 if g.t in BAD else 0
H[H<-1000]=np.nan
fig=plt.figure(figsize=(18,10.5)); plt.imshow(H,extent=[xs[0],xs[-1],zs[-1],zs[0]],cmap='terrain',vmin=-100,vmax=500); plt.colorbar()
plt.contourf(xs,zs,B,levels=[.5,1.5,2.5],colors=['k','r'],alpha=.45)
q=co.start(); P=[]
while q.blk<4: co.step(q,0x10,0,0); P.append((*W(q),q.blk+q.m))
P=np.array(P); plt.plot(P[:,0],P[:,2],'w-'); 
for v in np.arange(1.5,4,.05):
    k=np.argmin(abs(P[:,3]-v)); plt.text(P[k,0],P[k,2],'%.2f'%v,color='yellow',fontsize=8)
for n,(x,z) in dict(V1=(1208,3788),V2=(-428,1609),V3=(-31,2324),A=(-3429,2126),B=(-3200,1778),C=(-3509,1827)).items(): plt.plot(x,z,'mo'); plt.text(x,z,n,color='m',fontsize=14)
plt.xlim(xs[0],xs[-1]); plt.ylim(zs[-1],zs[0]); plt.tight_layout(); plt.savefig('map.png',dpi=70)
