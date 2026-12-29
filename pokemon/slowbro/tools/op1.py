from op import *
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); tag=sys.argv[1]
q0=2.58
g0=[q0,0.,114.88,m0[1],m0[3],m0[4],s0[1],s0[3],s0[4],yaw0,pit0,m0[0],s0[0],(6<<13)]
SG=np.array([.04,.05,.4,25,25,.15,25,25,.4,.015,.01,3,8])
if len(sys.argv)>3: pool=[c for c in pickle.load(open(sys.argv[3],'rb'))]
else: pool=[(0,0,g0)]
if MODE=='bank':
    for c in pool: c[2][6],c[2][7]=s0[1],s0[3]
    pool=[(0,0,c[2]) for c in pool if valid(c[2])]; print('start',len(pool))
import os; AS=A[(A[:,1]>-42)&(A[:,0]>48)&(A[:,0]<66)]; t=time.time(); n=0; top={}
from emu import Emu
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64',quiet=True); S={'b':None}
def gen():
    out=[]
    while len(out)<48:
        c=pool[int(len(pool)*rng.random()**2)][2]; g=list(c); k=rng.random(13)<.35; sc=10**rng.uniform(-1.5,.3)
        for i in np.nonzero(k)[0]: g[i]+=SG[i]*sc*rng.normal()
        if rng.random()<.15: g[1]=0.
        if rng.random()<.05: g[13]=int(rng.choice([6<<13,(5<<13)|11,g0[13]]))
        if rng.random()<float(os.environ.get('GL','0')):
            w=rng.random()
            if w<.6: Q=AS[rng.integers(len(AS))]; g[6],g[7]=(Q[0]-O[0])*100,(Q[1]-O[1])*100
            if w>.4: g[0]=rng.uniform(2.3,2.75); g[1]=rng.random()**3; ey=eye(g[0],g[1],g[2]); aa=math.atan2(g[6]-ey[0],g[7]-ey[2])+rng.choice([-1,1])*rng.uniform(.35,.5); rr=rng.uniform(450,600); g[3]=ey[0]+rr*math.sin(aa); g[4]=ey[2]+rr*math.cos(aa); g[5]=aa+math.pi+rng.uniform(-.8,.8); g[9]=(aa+math.atan2(g[6]-ey[0],g[7]-ey[2]))/2
        if rng.random()<.03: a=rng.uniform(-1,1); g[5]+=a
        if valid(g): out.append(g)
    return out
def cb(e):
    global pool,n
    if e.f==5: e.load('stub.st')
    if e.f<12: return
    if S['b'] is None or e.w(0x80500008)==48:
        if S['b']:
            R=[parse(e.rd(0x80680000+i*0x180,0x180)) for i in range(48)]; n+=48
            for g,r in zip(S['b'],R): v=val(r); pool.append((v[1],v[0],g,r['clr'][:3],r['tot'][:3],r['same']))
            pool.sort(key=lambda c:-c[0]); pool=pool[:40]
            if time.time()-t>T: e.stop(); return
        S['b']=gen()
        for i,g in enumerate(S['b']): e.wr(0x80510000+i*0x3a0,mk(g))
        e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,48)
e.run(cb); pickle.dump(pool,open('op1_%s.p'%tag,'wb')); print(n)
for c in pool[:3]: print(round(c[0],1),c[1],c[3:],[round(float(x),3) for x in c[2]])
