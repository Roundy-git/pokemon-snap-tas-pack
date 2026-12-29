from sg2 import *
from ph import prun
import numpy as np
f=sys.argv[1]; rec=open(W+f+'.ph','rb').read(); F=struct.unpack('>6f',rec[8:32]); print(F[:3])
Y=np.arange(*eval(sys.argv[2])); P=np.arange(*eval(sys.argv[3])); L=[]
for y in Y:
    for p in P: L.append(rec[:20]+struct.pack('>3f',F[0]+20*math.cos(p)*math.sin(y),F[1]+20*math.sin(p),F[2]+20*math.cos(p)*math.cos(y))+rec[32:])
R=prun(L,n=4); print('      '+' '.join('%5.3f'%p for p in P))
for i,y in enumerate(Y): print('%.3f '%y+' '.join('%5d'%R[i*len(P)+j]['score'] for j in range(len(P))))
b=max(range(len(R)),key=lambda i:R[i]['score']); print(R[b]['score'],Y[b//len(P)],P[b%len(P)],R[b]['px'][:5],R[b]['same'])
