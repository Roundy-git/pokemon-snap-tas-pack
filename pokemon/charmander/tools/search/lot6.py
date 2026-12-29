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
while time.time()-t0<secs:
    if len(BP)<10 or rng.random()<.25: c_=(ci+rng.randint(-3,3),rng.randint(3,26),rng.choice([14,16,18,20,22,26]))
    else: b=BP[min(len(BP)-1,int(rng.expovariate(.4)))][1]; c_=(b[0]+rng.choice([-1,0,0,1]),max(3,b[1]+rng.randint(-3,3)),rng.choice([b[2],b[2],14,16,18,20,22,26]))
    if c_ in seen or abs(c_[0])>14: continue
    seen.add(c_); back(P,near,z); nc+=1; f=0; g0=None; G=[]
    while P.T()<T0+5:
        P.step(*stick(c_,f)); f+=1; E,y,p=aim(P.e); tc=P.T()
        if g0 and T0-5<=tc-1<=T0+4 and tc-1>=lt+47: G.append((tc-1,g0[0]+.0009,g0[1]-(.0061 if c_[2]>=20 else .004 if c_[2]>=17 else .002),g0[2])+c_)
        g0=(y,p,f) if f>max(abs(c_[0])+4,c_[1]+1) else None
    if not G: continue
    V=[value(base,g[:3],rest) for g in G]; k=max(range(len(G)),key=lambda i:V[i]); BP.append((V[k],c_,G[k])); BP.sort(key=lambda b:-b[0])
    for v,g in sorted(zip(V,G),reverse=True)[:2]:
        kk_=tuple(np.round(g[:3],4))
        if v>(need if len(S)<25 else sorted([s[0] for s in S])[-15]) and kk_ not in thrown: thrown.add(kk_); throw(g,v)
P.e.close(); os.remove(near); print(nc,'paths; best rated',[(round(b[0]),[round(float(x),4) for x in b[2][:3]]) for b in BP[:6]]); print(len(S),'throws (sim, real, slip)',S); print('best',sorted([s[1] for s in S])[::-1][:12])
