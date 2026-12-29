from sq3 import *
C.seq3.restype=d_; C.seq3.argtypes=[dp,dp,ct.c_int]+[d_]*4+[dp]; b=np.zeros(24)
s0,f=s0of('/tmp/fl_M1.p',9999); print('real after',f['T'],s0.round(1).tolist()); print(C.seq3(P_(s0),P_(np.zeros(12)),0,1.342,.00008,0,.05,P_(b)),b.round(1).tolist()); C.setdbg(0)
s1,f1=s0of('log_H1.p',2304)
for w in (69,73,75,77,79,81,83):
    r=[]
    for dx,dz in((0,0),(2,0),(-2,0),(0,2),(0,-2)):
        r.append(round(C.seq3(P_(s1),P_(np.array([w,1699.2+dx,-3808.0+dz]+[0.]*9)),1,1.336,.00008,.022,.05,P_(b))))
    print(w,r)
