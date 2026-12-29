from qaim import *
w=ldb(open('st/pa.wb','rb').read()); w.nrand=0; q=pickle.load(open(sorted(glob.glob('xb/*.p'))[-1],'rb')); print(q[1:3])
z=fin(w,q[1],q[2]); print(shot(z)[0],z.step,dsc(z),z.c.t)
y=cpw(w)
for a in q[1]: VL.doact(co.c,C.byref(y),C.byref(Act(*a)))
print('after acts m',y.c.m,y.c.t,y.c.di,dsc(y)); r=ldb(open('st/rb.wb','rb').read()); print('ride',r.c.m,r.c.t,r.c.di)
S,z0=holdseq(y,q[2],54); print(len(S),z0.c.m,[u[0] for u in S][:40]); 
for i in range(q[2]-len(S)): wstep(z0,0,0,0)
print(dsc(z0))
S,z0=holdseq(r,q[2]-2,54); print(len(S),z0.c.m,[u[0] for u in S][:40]); 
