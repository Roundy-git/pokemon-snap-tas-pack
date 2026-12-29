# climb.py TAG I OUT SECS SEED K : hill climb of the next throw in the REAL game (stick may be held down while throwing). Every try is thrown for real and rated with the rest of the plan
from drv import *
import os,random
from run7 import snap,back
tag,I,out,secs,seed,K=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); t0=time.time(); rng=random.Random(seed)
inp,lt=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,I); r=distinct(sorted([x for x in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if x[1]],key=lambda b:-b[0]),K+1)[-1]; a=r[1][0]; rest=[tuple(x) for x in r[1][1:]]; T0=int(a[0])
P=L('c7%s%d'%(out,seed),st,secs+60); P.inp=list(inp); P.lt=lt; [P.step() for _ in range(6)]; P.settle(14); st1='/srv/bz/w/cs%d.State'%os.getpid(); P.e.save(st1); s1=snap(P); near=st1+'n'; R=[]; n=0
q0=capS(P); AN.doaim(vp(q0),ct.c_double(a[1])); CT=bool(q0[0]['cf'])
def run(g,nr,z):
    global n
    n+=1; dT,f0,Y,I_,f1,X=g; back(P,near,z); k=0
    while P.T()<T0-1+dT:
        P.step('',(int(math.copysign(X,I_)) if f1<=k<f1+abs(I_) else 0),-Y if k>=f0 else 0); k+=1
        if k>60: return None
    ln=P.T(); P.step('A',0,-Y if k>=f0 else 0); y=aim(P.e)[1:]
    while P.T()<ln+3: P.step()
    P.settle(14); c=capS(P)
    if int(c[0]['na'])<1: return None
    c0=c; I0=list(P.inp); w=rate(P,c,ln); return w[0],g,c0,I0,ln,y,w[1:]
PHY=float(os.environ['WIN'].split(',')[3])
from pen import pen
def fp(s,P_):
    """best photo of the plan, minus what apples hide"""
    v,T,b=evalx(s,P_)
    if v<=0: return (0,)
    B=(0,)
    for k in range(4):
        M=mons(b[0]); E=eyeS(b); w,o=pano(E,M)
        if w>0 and o[2]>-.39:
            w-=pen(E,M,b[0]['a'][:b[0]['na']])
            if w>B[0]: B=(w,int(b[0]['T']),o,M,E,None,P_)
        cr.run(b,1)
    return B
def rate(P,c,ln):
    q=c.copy(); f=final(c,rest)
    if not f[2]: return (0,)
    if not rest: AN.doaim(vp(q),ct.c_double(f[2][2][1]))
    while P.T()<ln+27: P.step()
    P.settle(14); d=capS(P); k=int(d[0]['T'])-int(q[0]['T'])
    if k<0: return (0,)
    AN.run(vp(q),k); q[0]['c'][:]=d[0]['c']; q[0]['a'][:]=d[0]['a']; q[0]['na']=d[0]['na']; b0=q.copy()
    if rest:
        B=fp(q,rest)
        for t in range(24):
            n=[(a[0]+rng.randint(-4,4),a[1]+rng.gauss(0,.02),a[2]+rng.gauss(0,.02)) if rng.random()<.8 else a for a in (B[6] if B[0] else rest)]; x=fp(q,n)
            if x[0]>B[0]: B=x
        return B
    B=(0,); T1=f[2][0]
    if T1-9>int(q[0]['T']): AN.run(vp(q),T1-9-int(q[0]['T']))
    for j in range(19):
        E=eyeS(q); M=mons(q[0]); v,o=pano(E,M)
        if v>0 and o[2]>-.39:
            v-=pen(E,M,q[0]['a'][:q[0]['na']])
            if v>B[0]: B=(v,int(q[0]['T']),o,M,E,b0.tobytes(),[])
        AN.run(vp(q),1)
    return B
def rs(c):
    b=fp(c.copy(),rest) if rest else fp(c.copy(),[]); return b
while time.time()-t0<secs:
    TP=sorted(R,key=lambda b:-b[0])[:5]; ex=len(R)<30 or rng.random()<.15
    c0=(rng.choice([-1,0,1]),a[1]+rng.gauss(0,.006),a[2]+rng.gauss(0,.007)) if ex or not TP else TP[min(len(TP)-1,int(rng.expovariate(1)))][1]
    back(P,st1,s1)
    if CT: P.step('C_Left' if wr(a[1]-aim(P.e)[1])>0 else 'C_Right'); P.wait(18)
    P.aimat(c0[1]+rng.gauss(0,.002),c0[2],T0-13); P.settle(14); P.e.save(near); z=snap(P)
    for t in range(9):
        TP=sorted(R,key=lambda b:-b[0])[:5]
        if not ex and t>3 and TP and abs(TP[0][1][1]-c0[1])<.006: c0=TP[0][1]
        dT=c0[0]+rng.choice([0,0,0,-1,1]); dT=max(-3,min(4,dT)); sg=.004 if ex else .0017; g=(c0[1]+rng.gauss(0,sg),c0[2]+rng.gauss(0,sg)); back(P,near,z)
        P.aimat(g[0],g[1],T0-1+dT,rng.choice([.0004,.001,.0015]))
        while P.T()<T0-1+dT: P.step()
        ln=P.T(); P.step('A'); ya=aim(P.e)[1:]; n+=1
        while P.T()<ln+3: P.step()
        P.settle(14); c=capS(P)
        if int(c[0]['na'])<1: continue
        b=rs(c); R.append((b[0],(dT,)+g,c,list(P.inp),ln,ya,b[1:]))
    TP=sorted(R,key=lambda b:-b[0]); print('%.0fs'%(time.time()-t0),n,'new' if ex else 'near','last9',[round(b[0]) for b in R[-9:]],'top',[round(b[0]) for b in TP[:4]],np.round(TP[0][1],4),np.round(TP[0][5],4),flush=True)
R.sort(key=lambda b:-b[0])
P.e.close(); os.remove(st1); os.path.exists(near) and os.remove(near)
pickle.dump([(b[0],b[1],b[2].tobytes(),b[3],b[4],b[6][5] if b[6] else rest,b[6]) for b in R[:40]],open('c7_%s_%d.p'%(out,seed),'wb')); print('plan',round(r[0]),a,'TOP',[round(b[0]) for b in R[:12]],n)
