from ver import *
R=pickle.load(open('c1.p','rb')); r=[r for r in R if r[3]==0b1101]; r.sort(key=lambda r:-r[0]); q,a=r[0][4],r[0][2]
q=q.copy(); 
for i in range(5):
    if i!=a: q[8+4*i]=-1
o,z=prun([rec(q,a)],dump=True,n=1)[0]
z=np.frombuffer(z,'>u2').reshape(-1,48,64); print(z.shape,o['px'][:3],[ (z[i]!=0xfffc).sum() for i in range(5)])
real=z[2]!=0xfffc
W=ct.c_float*(64*48)
print(score(a,q)[1:])
# our mask through eval2
E=eye(q); P=pos(q,a); out=(ct.c_int*5)(); dbg=(ct.c_ubyte*3072)()
L.eval2.argtypes=[dp,ct.c_double,ct.c_double,ct.c_int,ip,dp,ip,ub]
L.eval2(d_(E),q[3],q[4],1,(ct.c_int*1)(int(q[8+4*a])),d_(P),out,dbg); m=np.frombuffer(dbg,'u1').reshape(48,64)>0
print(m.sum(),real.sum(),(m&~real).sum(),(~m&real).sum())
for y in range(48): print(''.join('#' if m[y,x]&real[y,x] else 'm' if m[y,x] else 'r' if real[y,x] else '.' for x in range(64)))
pickle.dump((q,a,real),open('zz.p','wb'))
