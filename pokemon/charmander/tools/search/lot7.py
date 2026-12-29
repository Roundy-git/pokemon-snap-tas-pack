from drv import *
import os,random
from run7 import snap,back,value
# lot.py TAG I OUT SECS SEED [k] : many real throws of the LAST apple around the best plan; every good state is saved with its inputs
tag,I,out,secs,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),int(sys.argv[5]); kk=int(sys.argv[6]) if len(sys.argv)>6 else 0
t0=time.time(); rng=random.Random(seed); inp,lt=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,I)
r=distinct([x for x in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if x[1]],kk+1)[-1]; a=r[1][0]; rest=r[1][1:]; T0=int(a[0]); print(round(r[0]),r[1])
P=L('lo%s%d'%(tag,seed),st,secs+90); P.inp=list(inp); P.lt=lt; [P.step() for _ in range(6)]; P.settle(14); PX=.00433
def turn(P,yaw,pit,T):
    """smooth swing, then close the last cursor pixels with small nudges (stick below ~16 does nothing)"""
    px=py=0
    while P.T()<T:
        if DBG: print(P.T(),np.round(aim(P.e)[1:],3),P.inp[-1])
        E,y,p=aim(P.e); dy,dq=wr(yaw-y),pit-p
        if max(abs(dy),abs(dq))<.035:
            return
        x=max(-72,min(72,-dy*900)); v=max(-72,min(72,dq*900)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
        P.step('',int(x) if abs(x)>=16 else (int(math.copysign(20,-dy)) if abs(dy)>.006 else 0),int(v) if abs(v)>=12 else (int(math.copysign(14,dq)) if abs(dq)>.006 else 0))
DBG=seed==40; gy,gp_=rng.gauss(0,.01)+.045,rng.gauss(0,.008)-.015; turn(P,a[1]+gy,a[2]+gp_-.03,T0-11); print('wanted',round(a[1]+gy,3),round(a[2]+gp_,3),'have',np.round(aim(P.e)[1:],3),'T',P.T()); P.settle(14); base=capS(P); base[0]['p']-=.00014; near='/srv/bz/w/lo%d.State'%os.getpid(); P.e.save(near); z=snap(P); b0=len(P.inp); tr=[]
while P.T()<T0+13: P.step(); E,y,p=aim(P.e); tr.append((P.T()-int(P.done),y,p))
y0,p0=tr[4][1:]; ci,cj=round(wr(a[1]-y0)/PX),round((a[2]-p0)/PX); print('aim off',ci,cj)
def stick(c_,k): I,f0,Y=c_; return ('',(-25 if I>0 else 25) if k<abs(I) else 0,-Y if k>=f0 else 0)
def path(g,n):
    for k in range(n): P.step(*stick(g,k))
# hill climb over stick paths: replay a path, rate every possible release on it, throw at once when the rating is high
BP=[]; S=[]; seen=set(); thrown=set(); best=0; nc=0; need=6590
def throw(g,vs):
    global best
    back(P,near,z); path(g[4:],g[3]); P.step('A'); T=P.T()-1
    while P.T()<T+2: P.step()
    P.settle(14); c=capS(P); v=final(c,[])[0]; S.append((round(vs),round(v),T-g[0]))
    if v>6590 or v>best:
        best=max(v,best); nm='%s_%d_%d'%(out,I+1,round(v)); P.e.save('/srv/bz/w/%s.State'%nm); pickle.dump((list(P.inp),T,[],v,c.tobytes()),open(nm+'.p','wb')); print('  %.0fs'%(time.time()-t0),nm,'sim',round(vs),[round(float(x),4) for x in g],flush=True)
pl=[r_ for r_ in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if r_[1] and len(r_[1])==1]; pm_=max(r_[0] for r_ in pl); PL=[r_[1][0] for r_ in pl if r_[0]>pm_-60]
def meas(c_):
    """one replay: every possible release (step, aim, frames)"""
    back(P,near,z); f=0; g0=None; O={}
    while P.T()<T0+6:
        P.step(*stick(c_,f)); f+=1; E,y,p=aim(P.e); tc=P.T()
        if g0 and tc-1>=lt+47: O[g0[2]]=(tc-1,g0[0]+.0009,g0[1]-(.0061 if c_[2]>=20 else .004 if c_[2]>=17 else .002))
        g0=(y,p,f) if f>=3 else None
    return O
tm=time.time(); DY={}; ref=meas((ci,60,14))
for i_ in range(ci-4,ci+5):
    if i_!=ci: o_=meas((i_,60,14)); DY[i_]=lambda f,o_=o_: wr(o_[f][1]-ref[f][1]) if f in o_ and f in ref else None
DY[ci]=lambda f: 0.
CD=[]; nc=len(DY)
for f0,Y in rng.sample([(f0,Y) for f0 in range(2,28) for Y in (14,17,20,24)],104):
    if time.time()-tm>secs*.42: break
    o_=meas((ci,f0,Y)); nc+=1
    for f,(T,y,p) in o_.items():
        if f<=f0+1 or not T0-6<=T<=T0+5: continue
        for i_ in DY:
            if f<=abs(i_)+4: continue
            dy_=DY[i_](f)
            if dy_ is None: continue
            y_=y+dy_; d_=min(max(abs(wr(q_[1]-y_))/.006,abs(q_[2]-p)/.005,abs(q_[0]-T)/2.5) for q_ in PL)
            CD.append((d_,(T,y_,p,f,i_,f0,Y)))
CD.sort(key=lambda c:c[0]); print('paths',nc,'combinations',len(CD),'inside the window',sum(c[0]<1 for c in CD),'%.0fs'%(time.time()-t0),flush=True)
def vv(g): return value(base,g[:3],rest)
G=[]; k9=set()
for d_,g in CD:
    k_=tuple(np.round(g[:3],4))
    if k_ in k9: continue
    k9.add(k_); G.append(g)
    if len(G)>=2600: break
with mp.get_context('fork').Pool(2) as po: V=po.map(vv,G,chunksize=30)
od=sorted(range(len(G)),key=lambda i:-V[i]); print('best rated',[round(V[i]) for i in od[:12]],'%.0fs'%(time.time()-t0),flush=True); tt=time.time()
for i in od:
    if time.time()-tt>secs*.4 or V[i]<6540: break
    throw(G[i],V[i])
P.e.close(); os.remove(near); print(len(S),'throws (sim, real, slip)',S); print('best',sorted([s[1] for s in S])[::-1][:12])
