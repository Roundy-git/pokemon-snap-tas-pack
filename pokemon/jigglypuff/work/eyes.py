import sys; sys.path.insert(0,'/srv/sim/s')
from cart import *
import pickle
co=course('cave'); R={}
for w in range(0,240,20):
    q=co.start(wait=w); k=0
    while q.blk<4 and k<30000: co.step(q,0x10,0,0); k+=1
    while q.blk==4 and q.m<.5:
        co.step(q,0,0,0)
        if q.m>.34: R.setdefault(w,[]).append((q.m,*q.eye[:]))
M=np.arange(.35,.49,.01); Y=[]
for w,v in R.items():
    v=np.array(v); Y.append([np.interp(M,v[:,0],v[:,c]) for c in(1,2,3)])
Y=np.array(Y); 
for i,m in enumerate(M): print(round(m,3),Y[0,0,i].round(1),Y[0,2,i].round(1),'y',Y[:,1,i].min().round(),Y[:,1,i].max().round())
pickle.dump((M,Y[0,0],Y[0,2],Y[:,1].min(0),Y[:,1].max(0)),open('/srv/jp/eyes.p','wb'))
