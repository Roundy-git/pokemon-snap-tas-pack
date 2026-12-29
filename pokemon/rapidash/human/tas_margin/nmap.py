from amap import *
import sys
Y=np.arange(.37,.50,.01); P=np.arange(-.09,.021,.02)
R=[r for t in 'abc' for r in pickle.load(open('nom_%s.p'%t,'rb'))[0]]; J=[reaim(b,y,p) for k,_,b in R for p in P for y in Y]; O=prun(J,n=4); A=np.array([o['score'] for o in O]).reshape(len(R),len(P),len(Y)); print('yaw',np.round(Y,2))
for r,a in zip(R,A): 
    print('photo step',r[0],'share of aims >=5680: %d%%'%(100*np.mean(a>=5680)),'best',a.max())
    for p,l in zip(P,a): print('   pitch %+.2f'%p,l.tolist())
