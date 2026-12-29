from sl import *
import random; random.seed(900); D=1.563; P=[];G=[]
for sg,t,n in((.5,25.0,900),(.5,24.6,300),(.5,25.4,300),(1,24.6,300),(1,25.4,300)):
    for _ in range(n): P.append(mk(at_x(356+random.gauss(0,3)),None,t,41.3+random.gauss(0,D*sg),40.2+random.gauss(0,D*sg))); G.append((sg,t))
r=prun(P)
for g in dict.fromkeys(G): v=[a['score'] for a,h in zip(r,G) if h==g]; print(g,len(v),'4060+ %.1f%%'%(100*sum(q>=4060 for q in v)/len(v)),'4040+ %.0f%%'%(100*sum(q>=4040 for q in v)/len(v)))
