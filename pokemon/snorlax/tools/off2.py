from sl import *
import random; part=int(sys.argv[1]); random.seed(100+part); n=75; D=1.563
SPT={'yours':(352.76,20.5,40.0),'new':(362,42,38.8)}
O=[('ok',0)]+[('L',d) for d in(-4,-2,-1,1,2,4)]+[('H',d) for d in(-2,-1,1,2)]+[('X',d) for d in(-8.5,-4.25,4.25,8.5)]
P=[];G=[]
for k,(x,a,b) in SPT.items():
    for o in O:
        for _ in range(n):
            X,A,B=x+random.uniform(-1,1),a+random.uniform(-.4,.4),b+random.uniform(-.4,.4)
            if o[0]=='L': A+=o[1]*D
            if o[0]=='H': B+=o[1]*D
            if o[0]=='X': X+=o[1]
            P.append(mk(at_x(X),None,25.0,A,B)); G.append((k,o))
r=prun(P); pickle.dump((G,[a['score'] for a in r]),open(f'/tmp/w/off2_{part}.p','wb'))
