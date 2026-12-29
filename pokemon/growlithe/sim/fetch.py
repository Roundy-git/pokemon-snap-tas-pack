from base import *
import time; t=time.time()
L=[(58,a,float(x)) for a,st in((6,2),(5,3),(1,3),(4,3),(7,3),(0,7),(2,4),(3,4)) for x in range(0,LEN[a]+1,st)]
P=poses(L,'volcano'); print(len(L),sum(p is not None for p in P),time.time()-t)
for a in NAME:
    ex=[]
    for q,p in zip(L,P):
        if q[1]!=a: continue
        m=p['mats'].reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; w=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])[:,:3]; ex.append((q[2],*w.min(0).round(),*w.max(0).round()))
    ex=np.array(ex); print(NAME[a],'min',ex[:,1:4].min(0),'max',ex[:,4:].max(0),'height by time',[(int(t),int(h)) for t,h in ex[::4][:,[0,5]]])
