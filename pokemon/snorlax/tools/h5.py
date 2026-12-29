from sl import *
import random; random.seed(int(sys.argv[1])); D=1.563*.5; P=[];G=[]
for k,(x,a,b) in {'L':(356,20.5,40.7),'R':(356,41.3,40.2),'R359':(359,41.8,39.6),'new':(362,42,38.8),'new+.4up':(362,42,39.4)}.items():
    for _ in range(560): P.append(mk(at_x(x+random.gauss(0,3)),None,25.0,a+random.gauss(0,D),b+random.gauss(0,D))); G.append(k)
r=prun(P)
for g in dict.fromkeys(G): v=[a['score'] for a,h in zip(r,G) if h==g]; print(g,len(v),'4060+',sum(q>=4060 for q in v),'%.1f%%'%(100*sum(q>=4060 for q in v)/len(v)),'4040+ %.0f%%'%(100*sum(q>=4040 for q in v)/len(v)),'halved',sum(q<3000 for q in v))
