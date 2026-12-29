import sys
from fin import *
def opts(): 
    return []
def mid3(H,g):
    w,s,h,b,na,b2=g; S=H.copy()
    for _ in range(w): S.step(R)
    e=S.z.eye; tz=math.atan2(CX[3][0]-e[0],CX[3][1]-e[2]); q=round(wr(tz-S.yaw()[0])/(math.pi/2))
    seq={0:[(),(CR,CL)],1:[(CL,),(CL,)],-1:[(CR,),(CR,)],2:[(CL,CL),(CR,CR)],-2:[(CL,CL),(CR,CR)]}[q][s]
    turnhold(S,seq,h,R if b else 0)
    if bump(S): return None
    v,S,x=aimthrow(S,3,(),na,R if b2 else 0,rng=random.Random(1),tries=30)
    return None if v>50 or bump(S) else S
_mc={}
def val(H,hid,g,t,rng,n=30,wp=None):
    k=(hid,g)
    if k not in _mc:
        if len(_mc)>300: _mc.clear()
        _mc[k]=mid3(H,g)
    S=_mc[k]
    if S is None: return None
    q=tailrun(S,t)
    if not q: return None
    A,left,rr=q; na=left-NJ-1
    if na<22: return None
    B=A.copy()
    for i in range(left):
        B.step(R if i<rr else 0)
        if bump(B): return None
    if B.m.s[1]!='L' or B.m.n[1]<NJ+3: return None
    if not B.m.s[0]+B.m.s[2]=='LL': return None
    d=abs(B.z.m-.8513)*1500+abs(B.z.cp-.82)*150
    if d>16: return (-d,None)
    e=B.z.eye[:]; Q=pose(Lt(B.m,0,0),Lt(B.m,2,0),NJ,N4); c=climb(e,Q,*(wp or (W0,P0)),n,rng); return (c[0],c[1:],na,rr,[round(x,1) for x in e],(Lt(B.m,0,0),Lt(B.m,2,0)))
if __name__=='__main__':
    HS=[('full_4.p',0),('full_4.p',1),('full_1.p',0),('full_2.p',0),('full_3.p',0),('full_4.p',2),('full_2.p',1)]; H={h:head_of(*h) for h in HS}; out=[]
    rg=lambda: (rng.randrange(0,60),rng.randrange(2),rng.randrange(0,70),rng.randrange(2),rng.randrange(30,60),rng.randrange(2)); rt=lambda:(rng.choice([0,0,rng.randrange(0,30)]),rng.randrange(0,55),rng.randrange(0,142))
    while time.time()-t0<LIM:
        hid=HS[rng.choice([0,0,1,1,2,3,4,5,6])]; best=None
        for _ in range(25):
            g,t=rg(),rt(); v=val(H[hid],hid,g,t,rng,10)
            if v and (best is None or v[0]>best[0][0]): best=(v,g,t)
        if best is None: continue
        for i in range(260):
            if time.time()-t0>LIM: break
            v,g,t=best; g2,t2=list(g),list(t)
            for _ in range(rng.choice([1,1,2])):
                if rng.random()<.45: k=rng.randrange(6); g2[k]=1-g2[k] if k in(1,3,5) else max(0 if k!=4 else 28,min(70,g2[k]+rng.choice([-8,-3,-2,-1,1,2,3,8])))
                else: k=rng.randrange(3); t2[k]=max(0,min(142,t2[k]+rng.choice([-8,-3,-2,-1,1,2,3,8])))
            u=val(H[hid],hid,tuple(g2),tuple(t2),rng,25,v[1])
            if u and u[0]>=v[0]: best=(u,tuple(g2),tuple(t2))
        out.append((best[0][0],hid,best))
    out.sort(key=lambda o:-o[0]); pickle.dump(out,open('f2_%d_%d.p'%(N4,seed),'wb')); print(seed,len(out)); [print(o) for o in out[:3]]
