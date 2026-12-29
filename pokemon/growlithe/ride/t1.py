from g import *
r=pickle.load(open('st/root.p','rb'))
e=Biz('t1',secs=100); e.step(); e.load(st('start')); e.c={}
def er(z,c): return abs(z.blk+z.m-c['blk']-c['m'])*1000+sum(abs(z.eye[i]-c['eye'][i]) for i in range(3))*.05+sum(abs((z.at[i]-z.eye[i])-(c['at'][i]-c['eye'][i])) for i in range(3))*.2
c=cart(e); print(c)
B=[]
for w in range(0,600):
    z=co.start(w)
    for k in range(80):
        co.step(z,0,0,0)
        if z.m>c['m']+.002: break
        B.append((er(z,c),w,k+1))
B.sort(); print(B[:6])
w,k=B[0][1:]; z=co.start(w)
for _ in range(k): co.step(z,0,0,0)
g=G.__new__(G); g.e=e; g.inp=list(r); g.z=z; g.up=(0,0,0); g.err=0; g.lag=[]
g.save('s0')
for i in range(60):
    n=g.step('R'); 
    if i%6==0: print(i,n,round(g.last,3),g.z.blk,round(g.z.m,4))
e.close()
