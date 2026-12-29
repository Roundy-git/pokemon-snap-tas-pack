from rs import *
q,a,real=pickle.load(open('zz.p','rb')); E=eye(q); P=pos(q,a)
L.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ip,dp,ip,ub]
def mask(tl,dx=0,dy=0):
    L.settl(tl); out=(ct.c_int*5)(); dbg=(ct.c_ubyte*3072)(); L.eval2(d_(E),q[3],q[4],1,(ct.c_int*1)(int(q[8+4*a])),d_(P),out,dbg); return np.frombuffer(dbg,'u1').reshape(48,64)>0
m0,m1=mask(0),mask(1); print(m0.sum(),m1.sum(),real.sum(),(m1&~real).sum(),(real&~m1).sum())
for y in range(48): print(''.join('.r01'[0] if not(m0[y,x]|real[y,x]) else ('#' if m1[y,x] else 'A') if real[y,x] else ('1' if m1[y,x] else '0') for x in range(24,64)))
