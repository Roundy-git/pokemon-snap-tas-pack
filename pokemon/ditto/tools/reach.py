import sys; sys.argv=['x']; sys.path[:0]=['/srv/sim','/srv/sim/s']
from cart import *; from scipy import ndimage as nd
co=course('cave'); PS=[.20,.215,.23,.245,.26,.275,.29,.305]; M=[]
for p in PS:
    m=np.zeros((130,130),bool)
    for w in(0,60,120,180):
        s=co.start(wait=w)
        while not(s.blk==1 and s.m>=p): co.step(s,0x10 if (s.blk<1 or s.m<p-.05) else 0,0,0)
        Y=co.landings(s,contact=99); ok=(Y[...,3]<590)&(np.abs(Y[...,1]-1000)<25); X=Y[...,0][ok]; Z=Y[...,2][ok]; i=np.round((X+1300)/10).astype(int); j=np.round((Z-150)/10).astype(int); k=(i>=0)&(i<130)&(j>=0)&(j<130); m[j[k],i[k]]=1
    M.append(m); print(p,m.sum())
np.savez('reach.npz',ps=np.array(PS),m=np.array(M))
