exec(open('vw.py').read().split("if __name__")[0]); import struct,math,pickle
b=pickle.load(open('/tmp/cl/st/vo_c4_2_2_2.x','rb'))['b']; f=struct.unpack('>8f',b[:32]); print('head',[round(x,1) for x in f]); R=[struct.unpack('>I5f',b[32+24*n:56+24*n]) for n in range(12)]
for r in R: print(hex(r[0]),r[0]>>19,[round(x,2) for x in r[1:]])
ex=f[2]+6000 if abs(f[2])<4000 else f[2]
y0,p0=getv(b); print('view',y0,p0)
def add(b,sp,t,dy=0,first=False):
    w,at=(603<<19|87,t) if t<=35 else (603<<19|1<<13|88,min(11,t-35)); e=struct.pack('>I5f',w,at,sp[0]-6000,sp[1],sp[2]+3500,sp[3])
    n=next(i for i in range(12) if struct.unpack('>I',b[32+24*i:36+24*i])[0]==0xfff80000); return b[:32+24*n]+e+b[56+24*n:]
SP1=(4778.,0.,-3834.,5.7337); SP2=(5480.,0.,-1544.,4.042)
for sp in (SP1,SP2):
    dx=sp[0]-6000-f[2]; dz=sp[2]+3500-f[4]; print('biter bearing',math.atan2(dx,dz),'dist',math.hypot(dx,dz))
T=[0,5,10,15,20,25,30,35,38,41,46]
Q=[b]+[add(b,SP1,t) for t in T]; S=prun(Q,n=2); print('now',{k:S[0][k] for k in S[0]}); 
for t,s in zip(T,S[1:]): print(t,s['score'],s['same'],s['clr'][:6])
