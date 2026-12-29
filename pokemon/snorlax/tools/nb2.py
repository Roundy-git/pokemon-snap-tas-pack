from sl import *
import random; random.seed(11); G=[]
for k,(x,a,b) in enumerate(((361.5,43.65,39.15),(362,42,38.8))):
    for t in(24.6,25.0,25.4):
        for _ in range(230*(2 if t==25.0 else 1)): G.append((k,t,(x+random.uniform(-2,2),a+random.uniform(-.8,.8),b+random.uniform(-.8,.8))))
C=[m for k,t,m in G if k==1 and t==25.0]; r=prun([mk(at_x(m[0]),None,25.0,m[1],m[2]) for m in C]); H=[(m,S(a)) for m,a in zip(C,r) if a['score']>=4080]; print(H)
h=H[0][0]; random.seed(3); M=[(h[0]+random.uniform(-.5,.5),h[1]+random.uniform(-.16,.16),h[2]+random.uniform(-.16,.16)) for _ in range(1900)]
r=prun([mk(at_x(h[0]),None,25.0,h[1],h[2])]+[mk(at_x(m[0]),None,25.0,m[1],m[2]) for m in M]); print('again',S(r[0])); r=r[1:]
print(len(M),'4080+',sum(a['score']>=4080 for a in r),'4060+',sum(a['score']>=4060 for a in r)); print([(tuple(round(v,3) for v in m),S(a)) for m,a in zip(M,r) if a['score']>=4080])
P=mk(at_x(h[0]),None,25.0,h[1],h[2]); print(struct.unpack('>6f',P[8:32]))
