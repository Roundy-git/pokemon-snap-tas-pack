from sl import *
import random; part=int(sys.argv[1]); random.seed(500+part); n=int(sys.argv[2]); T=eval(sys.argv[3]); D=1.563
C={'L':(356,20.5,40.7),'R':(356,41.3,40.2),'new':(362,42,38.8),'yours':(352.76,20.5,40.0)}
P=[];G=[]
for k,(x,a,b) in C.items():
    for t in T:
        for _ in range(n): P.append(mk(at_x(x+random.gauss(0,3)),None,t,a+random.gauss(0,D),b+random.gauss(0,D))); G.append((k,t))
r=prun(P); s=[a['score'] for a in r]; pickle.dump((G,s),open(f'/tmp/w/h2h_{part}.p','wb'))
for g in dict.fromkeys(G): v=[q for q,h in zip(s,G) if h==g]; print(g,len(v),'4060+ %.1f%%'%(100*sum(q>=4060 for q in v)/len(v)),'4040+ %.0f%%'%(100*sum(q>=4040 for q in v)/len(v)),'halved',sum(q<3000 for q in v),'min',min(v))
