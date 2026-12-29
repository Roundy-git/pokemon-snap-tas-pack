import sys; A=sys.argv; sys.argv=['x']
from G import *
from sq3 import *
C.seq3.restype=d_; C.seq3.argtypes=[dp,dp,ct.c_int]+[d_]*4+[dp]
# fl.py TAG STATE LOGS T0 "[w,x,z]" jit secs seed
tag,st,logs,T0,u,jit,secs,seed=A[1],A[2],A[3],int(A[4]),eval(A[5]),float(A[6]),float(A[7]),int(A[8]); os_=float(A[9])
rng=np.random.default_rng(seed); g=P(tag); e=g.e; t0=time.time(); i=0; bst=0; base=[f for l in logs.split(',') for f in pickle.load(open(l,'rb'))]
while time.time()-t0<secs:
    j=jit*(i>0 or seed>1); w,x,z=u[0]+rng.normal(0,j),u[1]+rng.normal(0,j),u[2]+rng.normal(0,j); TL=T0+w; g.load(st); LOG=[]; g.on=None
    kk=0
    while g.T<TL-76:
        g.step(('C_Left','C_Right')[kk%2]); ride(g,17); kk+=1
    if trk(g,T_land(g,x,z,avoid=0),land=TL,mx=200,verb=0) is None: continue
    n0=0; ok=0; pre_=[it['p'] for it in items(e) if it['st']==2]
    while n0<90 and not ok:
        g.step(); n0+=1; ok=any(it['id']==163 and it['st']==2 and math.hypot(it['p'][0]-x,it['p'][2]-z)<60 and all(math.hypot(it['p'][0]-r[0],it['p'][2]-r[2])>1.5 for r in pre_) for it in items(e))
    if not ok: i+=1; continue
    f0=full(g); Tl=g.T; ride(g,3); f=full(g); pickle.dump(base+[f0,f],open('/tmp/fl_%s.p'%tag,'wb')); s0,ff=s0of('/tmp/fl_%s.p'%tag,g.T); b=np.zeros(24)
    i+=1; uu=np.zeros(12); uu[:3]=u[3:6]; s=C.seqopt3(seed*100+i,os_,P_(s0),1,f['q'][0],.00008,.022,.05,60.,330.,P_(uu),P_(b))
    if s<5700: print(i,'T%d'%Tl,round(s),end=' ',flush=True); continue
    t,v=cam([tuple(b[4+5*k:9+5*k]) for k in range(3)],b[0]-.02,b[0]+.02,0,.35,85.3,114.7,250,400)
    print(i,'T%d'%Tl,round(s),round(t),end=' ',flush=True)
    if t>bst:
        bst=t; g.save(tag); pickle.dump(base+[f0,f],open('log_%s.p'%tag,'wb')); pickle.dump((t,v,b,g.T,uu),open('fl_%s.p'%tag,'wb')); print('\n  land',[round(k,1) for k in (w,x,z)],[[round(a,1) for a in it['p']] for it in f['it'] if it['st']==2][-1],'q%.3f photo in %d steps'%(f['q'][0],b[3])); print('  next',f['T'],uu[:3].round(1).tolist()); show(t,v)
print(); e.close()
