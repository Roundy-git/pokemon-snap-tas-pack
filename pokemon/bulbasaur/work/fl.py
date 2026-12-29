import sys; A=sys.argv; sys.argv=['x']
from G import *
from sq3 import *
C.seq3.restype=d_; C.seq3.argtypes=[dp,dp,ct.c_int]+[d_]*4+[dp]
# fl.py TAG STATE LOGS T0 "[w,x,z]" jit secs seed
BAR=float(A[9]) if len(A)>9 else 5700; tag,st,logs,T0,u,jit,secs,seed=A[1],A[2],A[3],int(A[4]),eval(A[5]),float(A[6]),float(A[7]),int(A[8])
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
    s=C.seq3(P_(s0),P_(np.zeros(3)),0,f['q'][0],.00008,0,.05,P_(b)); i+=1
    if s<5700: print(i,'T%d'%Tl,round(s),end=' ',flush=True); continue
    if s<BAR: print(round(s),end=' ',flush=True); continue
    M_=[tuple(b[4+5*k:9+5*k]) for k in range(3)]; TP=g.T+int(b[2]); yy=100-14.7*math.cos(2*math.pi*(TP-2341)/240); t,v=cam(M_,1.376,1.384,.06,.14,yy-.7,yy+.7,250,900)
    print(i,'T%d'%Tl,round(s),round(t),end=' ',flush=True)
    if t>=5990:
        nn='%s_%d'%(tag,i); g.save(nn); pickle.dump(base+[f0,f],open('log_%s.p'%nn,'wb')); pickle.dump((t,v,b,g.T),open('fl_%s.p'%nn,'wb')); print('SAVED',nn,end=' ')
    if t>bst:
        bst=t; g.save(tag); pickle.dump(base+[f0,f],open('log_%s.p'%tag,'wb')); pickle.dump((t,v,b,g.T),open('fl_%s.p'%tag,'wb')); print('\n  land',[round(k,1) for k in (w,x,z)],[[round(a,1) for a in it['p']] for it in f['it'] if it['st']==2][-1],'q%.3f photo in %d steps'%(f['q'][0],b[3])); show(t,v)
print(); e.close()
