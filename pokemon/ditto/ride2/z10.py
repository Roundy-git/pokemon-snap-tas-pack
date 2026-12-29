from z5 import *; import numpy as np
sys.argv=['x']; AL.gout.restype=fl; UV=((fl*2)*3).in_dll(AL,'UV'); fl.in_dll(AL,'VX').value=.36; fl.in_dll(AL,'VY').value=.27
V,R=pickle.load(open('/tmp/z8.p','rb')); V=[wb(b) for b in V]
E1=[];E2=[]
for z in V[:60]:
    g=AL.gout(C.byref(z)); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; M=scene(z); e=tuple(a-b_ for a,b_ in zip(z.c.eye,z.c.vel)); s,m=compose('cave',z.c.blk,M,e); r=fast(s,e,at_of(e,y,p),m)
    for i in range(3): 
        E1.append((r.tot[i],UV[i][1],r.clr[i]/max(1,r.tot[i]),UV[i][0]/UV[i][1],z.v[i].at,(z.v[i].yaw-math.atan2(M[i]['pos'][0]-e[0],M[i]['pos'][2]-e[2]))%6.283,math.hypot(M[i]['pos'][0]-e[0],M[i]['pos'][2]-e[2]),i,math.atan2(M[i]['pos'][0]-e[0],M[i]['pos'][2]-e[2])-y))
E=np.array(E1); print('tot ratio',np.mean(E[:,1]/E[:,0]),np.std(E[:,1]/E[:,0])); q=E[:,3]-E[:,2]; print('share diff',q.mean(),q.std()); o=np.argsort(-abs(q))[:14]; print(np.round(E[o],2)); o=np.argsort(-abs(E[:,1]/E[:,0]-1))[:8]; print(np.round(E[o],2))
