from sl import *
import random; random.seed(31); n=50; D=1.563
SPT={'yours':(352.76,20.5,40.0),'new':(362,42,38.8)}
O=[('ok',0)]+[('snor right deg',d) for d in(-6,-4,-2,-1,1,2,4,6)]+[('snor lower deg',d) for d in(-6,-4,-2,-1,1,2,4,6)]+[('cart x',d) for d in(-40,-20,-10,-5,5,10,20,40)]
P=[];G=[]
for k,(x,a,b) in SPT.items():
    for o in O:
        for _ in range(n):
            X,A,B=x+random.uniform(-.5,.5),a+random.uniform(-.3,.3),b+random.uniform(-.3,.3)
            if o[0]=='snor right deg': A+=o[1]*D
            if o[0]=='snor lower deg': B+=o[1]*D
            if o[0]=='cart x': X+=o[1]
            P.append(mk(at_x(X),None,25.0,A,B)); G.append((k,o))
r=prun(P); pickle.dump((G,r),open('/tmp/w/off.p','wb'))
for o in O:
    print(o,end=' ')
    for k in SPT:
        v=sorted(a['score'] for a,h in zip(r,G) if h==(k,o)); w=[a for a,h in zip(r,G) if h==(k,o)]
        print(f"| {k} med {v[n//2]} min {v[0]} max {v[-1]} 4060:{sum(s>=4060 for s in v)*2}% 4040:{sum(s>=4040 for s in v)*2}% low {sum(s<3500 for s in v)} ctr0 {sum(a['ctr'][2]==0 for a in w)}",end=' ')
    print()
