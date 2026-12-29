from sl import *
import random,collections; random.seed(11); n=int(sys.argv[1])
SP_={'4080 spot':(361.5,43.65,39.15),'right, tighter in':(362,42,38.8),'Roundy 4060 spot':(352.76,20.5,40.0)}
P=[];G=[]
for k,(x,a,b) in SP_.items():
    for t in(24.6,25.0,25.4):
        for _ in range(n*(2 if t==25.0 else 1)): P.append(mk(at_x(x+random.uniform(-2,2)),None,t,a+random.uniform(-.8,.8),b+random.uniform(-.8,.8))); G.append((k,t))
r=prun(P)
for g in dict.fromkeys(G):
    v=[a['score'] for a,h in zip(r,G) if h==g]; print(g,len(v),'4080+',sum(s>=4080 for s in v),'4060+ %.3f'%(sum(s>=4060 for s in v)/len(v)),'4040+ %.3f'%(sum(s>=4040 for s in v)/len(v)),'4020+ %.3f'%(sum(s>=4020 for s in v)/len(v)),'mean',round(sum(v)/len(v)))
