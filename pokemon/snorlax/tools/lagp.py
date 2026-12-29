from sl import *
import random,collections; random.seed(21); n=300
P=[];G=[]
for k,(x,a,b) in {'new':(362,42,38.8),'Roundy':(352.76,20.5,40.0)}.items():
    for t in(24.4,24.8,25.2,25.6):
        for _ in range(n): P.append(mk(at_x(x+random.uniform(-2,2)),None,t,a+random.uniform(-.8,.8),b+random.uniform(-.8,.8))); G.append((k,t))
r=prun(P)
for g in dict.fromkeys(G):
    v=[a['score'] for a,h in zip(r,G) if h==g]; print(g,'4060+',sum(s>=4060 for s in v),'4040+ %.2f'%(sum(s>=4040 for s in v)/n),'4020+ %.2f'%(sum(s>=4020 for s in v)/n),'low',sum(s<3500 for s in v))
