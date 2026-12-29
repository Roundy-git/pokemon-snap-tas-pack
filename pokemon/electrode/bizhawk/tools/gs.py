import sys; sys.path.insert(0,'/tmp/w'); from base0 import *; import math
def mk(p,E,y,pi):
    A=(E[0]+20*math.cos(pi)*math.sin(y),E[1]+20*math.sin(pi),E[2]+20*math.cos(pi)*math.cos(y)); q=bytearray(p); q[8:20]=struct.pack('>3f',*E); q[20:32]=struct.pack('>3f',*A); return bytes(q)
J=[];K=[]
for s in ('none','12345678','DEADBEEF','CAFE1234','0BADF00D'):
    p=pickle.load(open('sd_%s.p'%s,'rb'))['go']['ph'][-1]; E0=struct.unpack('>3f',p[8:20])
    for dx in (331.1,332.5,333.6):
        E=(dx,E0[1]+(dx-E0[0])*.02,E0[2]+(dx-E0[0])*.14)
        for y in [-1.4605+.0005*i for i in range(8)]:
            for pi in [-.042+.003*i for i in range(8)]: J.append(mk(p,E,y,pi)); K.append((s,dx))
R=prun(J); from collections import Counter
for k in dict.fromkeys(K): c=[r['score'] for r,q in zip(R,K) if q==k]; print(k,'max',max(c),'n5250',c.count(5250),'n5240+',sum(v>=5240 for v in c),'of',len(c))
