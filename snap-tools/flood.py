import sys,math,pickle; sys.path.insert(0,'/tmp/w/emu'); from hm import *
from collections import deque
S=20
def ok(x,z):
    g=ground(x,z); return g is not None and g[1] not in BAD
c={}
def o(i,j):
    if (i,j) not in c: c[i,j]=ok(-1921+i*S,897+j*S)
    return c[i,j]
q=deque([(0,0)]); seen={(0,0)}
while q and len(seen)<60000:
    i,j=q.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        n=(i+a,j+b)
        if n in seen: continue
        # step moves only if destination ok and 50 units ahead ok
        if o(*n) and ok(-1921+(i+a*2.5)*S,897+(j+b*2.5)*S): seen.add(n); q.append(n)
xs=[-1921+i*S for i,j in seen]; zs=[897+j*S for i,j in seen]
print('reachable cells',len(seen),'x',min(xs),max(xs),'z',min(zs),max(zs))
pickle.dump([(x,z) for x,z in zip(xs,zs)],open('/tmp/w/reach.p','wb'))
R={(round((x+2600)/40),round((2600-z)/50)) for x,z in zip(xs,zs)}
for j,z in enumerate(range(2600,300,-50)): print('%5d '%z+''.join('o' if (i,j) in R else ('.' if ok(x,z) else '#') for i,x in enumerate(range(-2600,200,40))))
