# l2.py seed secs world tx tz : go on until the cart is in block 2, first Vulpix at (tx,tz) and eating there
from lure import *
seed=int(sys.argv[1]); secs=float(sys.argv[2]); wf=sys.argv[3]; T_=(float(sys.argv[4]),float(sys.argv[5])); rg=random.Random(seed); w0=ldw(wf); K=10; t0=time.time(); D=6
RT2=RT[:3]+[T_]
def fin(z,mx=700):
    z=cpw(z)
    while z.c.blk<2 and z.step-w0.step<mx*9: wstep(z,0x10,0,0)
    return z
beam=[(9e9,w0,[])]; best=(9e9,None,None)
for d in range(D):
    C_=[]; te=t0+secs*(d+1)/D; loc={}
    while time.time()<te and beam:
        for bi,(s,w,h) in enumerate(beam):
            a=act(rg,rg.choice(loc[bi])[1] if bi in loc else None); 
            if bi not in loc or rg.random()<.2: a=a[:5]+(rg.random()<.35,)
            z=cpw(w)
            if not do(z,a) or z.c.blk>=2: continue
            f=fin(z); p=wx(f,0); cst=left(p,RT2)+(0 if f.v[0].st in(APP,EAT) else 300)+.1*(f.step-w0.step)+(1e4 if f.v[0].st==IDLE else 0)
            if cst<best[0]: best=(cst,h+[a],p,SN[f.v[0].st],f.step-w0.step)
            g_=look(z,120); e=left(wx(g_,0),RT2)+(0 if g_.v[0].st in(APP,EAT) else 400)+.25*(z.step-w0.step)
            l=loc.setdefault(bi,[]); l.append((e,a)); l.sort(key=lambda t:t[0]); del l[4:]
            C_.append((e,z,h+[a]))
        if len(C_)>3000: C_.sort(key=lambda t:t[0]); del C_[300:]
    C_.sort(key=lambda t:t[0]); beam=[]; cnt={}
    for c in C_:
        k=str(c[2][:-1])
        if cnt.get(k,0)>=3: continue
        cnt[k]=cnt.get(k,0)+1; beam.append(c)
        if len(beam)==K: break
    print(seed,d,'best',round(best[0]),best[2:],len(best[1] or []),flush=True)
pickle.dump([best],open('l2_%d.p'%seed,'wb'))
