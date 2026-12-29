from b import *
from cart import *
co=course('valley')
e=Biz('t0',secs=110); e.step(); menu(e)
while e.n<900:
    e.step('A' if 230<=e.n<=290 and e.n%6==0 else '')
    if e.n>200 and e.n%2==0:
        c=cart(e)
        if c['m']>0.0 and c['blk']==0: break
print(e.n,cart(e)); b0=e.w(0x80366BAC); 
b=b0; W=[]
while b>>31: d=e.w(b+4); W.append((e.w(b),[100*e.rf(d+4+4*i) for i in range(3)])); b=e.w(b+0xc)
print(W); c=cart(e)
best=[]
for wt in range(0,600):
    z=co.start(wt)
    for k in range(4):
        co.step(z,0,0,0); best.append((sum(abs(z.eye[i]-c['eye'][i]) for i in range(3)),wt,k,z.m))
best.sort(); print(best[:6]); e.save(st('start')); pickle.dump(e.log,open('root.p','wb')); e.close()
