import pickle,sys
from sim import *
_,_,rec=pickle.load(open(sys.argv[1],'rb'))
ys=[2.962+.002*i for i in range(13)]; ps=[.316+.004*i+int(sys.argv[2])*.028 for i in range(7)]; q=struct.unpack('>3f',rec[8:0x14]); B=[]
for p in ps:
    for y in ys: B.append(setf(rec,8,*q,q[0]+20*math.cos(p)*math.sin(y),q[1]+20*math.sin(p),q[2]+20*math.cos(p)*math.cos(y)))
R=prun(B); print('      ',*('%5.3f'%y for y in ys))
for i,p in enumerate(ps): print('%.3f'%p,*('%5d'%R[i*len(ys)+j]['score'] for j in range(len(ys))))
