# from b3: hold in block 3, then record the three at every step T0..T1; also the simulator's camera height by tick
from jp import *
g=JG('t7',112); g.load('b4'); t0=time.time(); d='C_Left'; lt=-99; R={}
o=[(m[1],m[4]) for m in g.jm()]
while g.T()<4990 and time.time()-t0<100:
    if g.z.m>.15 and g.e.w(0x80040CF4)-lt>=18: g.e.step(d); lt=g.T(); d={'C_Left':'C_Right','C_Right':'C_Left'}[d]
    else: g.e.step('')
    if g.T()>=4966: R.setdefault(g.T(),[]).append([m for m in g.jm() if m[0]==39])
pickle.dump(R,open('/srv/dt/st/rec_b4.p','wb')); print(sorted(R)); 
for T in sorted(R): 
    print(T,len(R[T]),[(m[2],m[3],[round(v,1) for v in m[4]],round(m[5],3)) for m in R[T][-1]])
g.e.close()
