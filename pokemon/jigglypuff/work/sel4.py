from j22 import *
L=[x for x in pickle.load(open('st/aims4.p','rb')) if x[1][1]>=6570]; o=[]
for x in L:
    if all(abs(x[1][3][0]-y[1][3][0])*200+abs(x[1][3][1]-y[1][3][1])+abs(x[1][3][2]-y[1][3][2])>.0008 for y in o): o.append(x)
print(len(L),len(o)); [print(*x) for x in o[:12]]; pickle.dump([(x[0],x[1],seq(x[0])) for x in o],open('st/sel4.p','wb'))
