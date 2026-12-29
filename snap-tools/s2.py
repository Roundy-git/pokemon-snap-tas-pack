import json
from s1 import *; import random
random.seed(int(sys.argv[1])); t0=time.time(); ph=[];meta=[]
rng=json.loads(sys.argv[2]) if len(sys.argv)>2 else dict(x=[-2130,-2084],t=[0,50],px=[4,22],py=[4,10])
for _ in range(int(sys.argv[3]) if len(sys.argv)>3 else 3300):
    x,t,px,py=[random.uniform(*rng[k]) for k in('x','t','px','py')]
    E=eye_at(x); at,_=aim_px(E,M2C,px,py); ph.append(setpk(setf(hid,8,*E,*at),1,t=t)); meta.append((x,t,px,py))
r=prun(ph); pickle.dump((meta,r),open(f'/tmp/w/s2_{sys.argv[1]}.p','wb'))
import collections
b=[bonus(a['clr'][1],a['tot'][1]) if a['tot'][1] else 0 for a in r]; print(len(ph),time.time()-t0,sorted(collections.Counter(b).items()))
for q in sorted(zip(b,[(a['clr'][1],a['tot'][1]) for a in r],[[round(v,2) for v in m] for m in meta]),reverse=True)[:8]: print(q)
h=collections.defaultdict(list)
for v,m in zip(b,meta): h['x',int(m[0]//6*6)].append(v); h['t',int(m[1]//5*5)].append(v); h['py',int(m[3])].append(v)
print({k:(round(sum(v)/len(v)),sum(z>=80 for z in v)) for k,v in sorted(h.items())})
