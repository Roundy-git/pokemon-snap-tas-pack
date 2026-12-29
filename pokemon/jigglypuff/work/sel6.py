import sys; A9=list(sys.argv); sys.argv=['x','1','0']+A9[1:]
from j24 import *
L=[x for x in pickle.load(open('st/aims_%s.p'%A9[1],'rb')) if x[1][1]>=6580]; o=[]
for x in L:
    if all(abs(x[1][3][0]-y[1][3][0])*200+abs(x[1][3][1]-y[1][3][1])+abs(x[1][3][2]-y[1][3][2])>.0008 for y in o): o.append(x)
print(len(L),len(o)); [print(*x) for x in o[:12]]; pickle.dump([(x[0],x[1],seq(x[0])) for x in o],open('st/sel_%s.p'%A9[1],'wb'))
