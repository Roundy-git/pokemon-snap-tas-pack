from sl import *
t0=time.time(); ph=[];M=[]
for x in (357.22,359.35,359.485,360.835,361.48,362.37,363.6):
    E=at_x(x)
    for i in range(20):
        for j in range(16):
            m=(x,42.9+.05*i,39.0+.05*j); ph.append(mk(E,None,25.0,m[1],m[2])); M.append(m)
r=prun(ph); print(len(ph),time.time()-t0); pickle.dump((M,r),open('/tmp/w/tol.p','wb'))
import collections
for x in sorted({m[0] for m in M}):
    v=[(a['score'],round(m[1],2),round(m[2],2),a['clr'][2],a['tot'][2]) for m,a in zip(M,r) if m[0]==x]; c=collections.Counter(q[0] for q in v); print(x,sorted(c.items(),reverse=True)[:3],sorted(v,reverse=True)[:5])
