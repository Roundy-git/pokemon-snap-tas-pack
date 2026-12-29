from lib import *
import itertools
k=int(sys.argv[1]); e=open_('s2%d'%k); t0=time.time(); R=[]
G=[(d,n,x) for d in (30,36,42) for n in (12,14,16,18) for x in (0,30,-30)][k::3]
for d,n,x in G:
    if time.time()-t0>85: break
    e.load(W+'k1340.State'); L=[]
    def st(*a): e.step(*a); L.append(a)
    f=1341
    while f<1402-d-n: st(); f+=1
    for i in range(n): st('',x,80)
    st('B',x,80)
    l=None; hit=None
    for i in range(75):
        st(); 
        if i>25 or i<2:
            it=items(e); 
            if i==1: T0=T(e)
            if it and it[-1]['st']!=1 or (it and i==74): pass
        if i>30:
            m=mons(e)
            if AN.get(m[2]['anim'])=='run' or AN.get(m[3]['anim'])=='run': hit=(T(e),AN.get(m[1]['anim']),AN.get(m[2]['anim']),AN.get(m[3]['anim'])); break
    it=items(e); p=[round(v) for v in it[-1]['p']] if it else None
    print(d,n,x,'throw',T0,'at',p,'d2 %.0f d3 %.0f'%(math.dist(p,(1696,273,-1304)),math.dist(p,(1898,354,-1230))) if p else '','hit',hit,flush=True)
    if hit and hit[1]=='run': pickle.dump(L,open('s2_%d_%d_%d.p'%(d,n,x),'wb')); e.save(W+'L1_%d_%d_%d.State'%(d,n,x))
e.close()
