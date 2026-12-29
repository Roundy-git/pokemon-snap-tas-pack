import sys; sys.path[:0]=['/srv/star']
import numpy as np,ctypes as ct,pickle,time
from pth import T
E=np.load('E.npy'); R=pickle.load(open('R.p','rb')); X=ct.CDLL('./prox.so'); L=min(len(t) for t in T.values()); P=np.stack([T[k][:L] for k in(1,2,3)]).astype(float).copy()
near=np.array([np.linalg.norm(P.reshape(-1,3)-e,axis=1).min()<650 for e in E]); I=np.where(near)[0]; print(len(E),len(I)); E=E[I].astype(float).copy()
D=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_double))
for nm,a,b,c in (('real rules',60,200,121),('all free',0,200,0)):
    o=np.zeros((len(E),4)); t=time.time(); X.run(D(E),len(E),D(P),L,a,b,c,1,D(o)); k=np.argsort(-o[:,0]); print(nm,round(time.time()-t,1)); used=[]
    pickle.dump((I,o),open('prox_%d_%d.p'%(a,c),'wb'))
    for i in k:
        if all(np.linalg.norm(E[i]-E[j])>150 or abs(o[i,1]-o[j,1])>40 for j in used): used.append(i); print(int(o[i,0]),o[i,1:].astype(int),R[I[i]][0],E[i].round(),[int(np.linalg.norm(P[q][int(o[i,1+q])]-E[i])) if o[i,1+q]<L else -1 for q in range(3)])
        if len(used)>=9: break
