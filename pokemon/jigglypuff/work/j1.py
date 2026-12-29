from jt import *
g=JG('t1',100); g.load('i3100'); dT=g.T()-g.z.t; print('dT',dT,'z',g.z.t,g.z.m,g.z.di,g.z.thr)
J2=0x9378; T1=lambda t:(-877.,1632.,-1359.,60.)
print([m for m in g.jm()])
best=None
for sd in range(3):
    g.load('i3100'); h=ridethrow(g,'A',T1,1958-dT,1986-dT,1975-dT,seed=sd,secs=4)
    print('pred',h and h+dT,'now',g.T(),len(g.inp)); 
    if h is None: continue
    w=watch(g,J2,'8bf00',90); print(' hit',w,g.T())
    if w and (best is None or abs(w-1975)<best): best=abs(w-1975); g.save('h1')
g.e.close()
