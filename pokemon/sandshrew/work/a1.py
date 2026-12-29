from base import *
for a in range(0x80117b14,0x80117b14+144,48): pass
from r import w,f
SH=[(100*f(a+8),100*f(a+16),f(a+0x18)) for a in (0x80117b14,0x80117b74,0x80117b44)]; print(SH)
S=co.start(); print('nblocks',co.nb,'start blk',S.blk,S.m)
R=lambda:None
for b in (0,1,2):
    E=co.road(b,lines=5,every=6); print(b,len(E),E[0],E[-1]); np.save('/srv/v/road%d.npy'%b,E)
import ctypes
for b in range(3):
  try: off=[co.ram]; 
  except: pass
E=np.load('/srv/v/road0.npy')
for i,s in enumerate(SH):
    d=np.hypot(E[:,0]-s[0],E[:,2]-s[1]); k=np.argsort(d)[:1][0]; print('S%d'%(i+1),'ground',gt(s[0],s[1]),'closest',d[k],E[k])
    for lat in np.unique(E[:,4]): q=E[E[:,4]==lat]; dd=np.hypot(q[:,0]-s[0],q[:,2]-s[1]); j=dd.argmin(); print('   lat',lat,round(dd[j]),np.round(q[j],3))
