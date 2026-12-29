from sl import *
import random,collections; random.seed(5); t0=time.time(); ph=[];G=[]
sets={'right t25.0':(25.0,42,45,38.7,40.2),'left t25.0':(25.0,19,22,39.5,41),'right t24.8':(24.8,42,45,38.7,40.2),'right t25.2':(25.2,42,45,38.7,40.2)}
for k,(t,a,b,c,d) in sets.items():
    for _ in range(1200): ph.append(mk(at_x(random.uniform(346,366)),None,t,random.uniform(a,b),random.uniform(c,d)));G.append(k)
r=prun(ph)
for k in sets:
    v=[a for g,a in zip(G,r) if g==k]; c=collections.Counter(a['score'] for a in v); print(k,sorted(c.items(),reverse=True)[:6],'mean share',round(sum(a['clr'][2]/a['tot'][2] for a in v)/len(v),4))
print(time.time()-t0)
