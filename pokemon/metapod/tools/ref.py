import sys
from full2 import *
def replay(log):
    S=Sim()
    for a in log: S.step(*a)
    return S
def head_of(f,i=0):
    """state just after the third drop's throw"""
    o=pickle.load(open(f,'rb'))[i]; ths=[t for t,e in o[4] if e=='throw']; return replay(o[7][:ths[2]])
def turnhold(S,seq,h,b):
    for j,c in enumerate(seq):
        S.step(b|c)
        while S.z.turn: S.step(b)
        for _ in range(h if j<len(seq)-1 else 1):
            S.step(b)
def mid2(H,rng):
    S=H.copy()
    for _ in range(rng.choice([0,rng.randrange(0,40)])): S.step(R)
    # view direction now: find front
    e=S.z.eye; tz=math.atan2(CX[3][0]-e[0],CX[3][1]-e[2]); q=round(wr(tz-S.yaw()[0])/(math.pi/2))
    h=rng.randrange(0,75); b=rng.choice([R,R,0])
    seq={0:rng.choice([(),(CR,CL)]),1:(CL,),-1:(CR,),2:rng.choice([(CL,CL),(CR,CR)]),-2:rng.choice([(CL,CL),(CR,CR)])}[q]
    turnhold(S,seq,h,b)
    if bump(S): return None
    v,S,x=aimthrow(S,3,(),rng.randrange(30,55),rng.choice([R,R,0]),rng=rng,tries=40)
    if v>63: return None
    if bump(S): return None
    return S
def tail3(S,rng,n4=142,nj=38):
    Q=S.copy(); g=0
    while Q.m.s[3]!='F' and g<40: Q.step(R); g+=1
    if Q.m.s[3]!='F': return None
    left=n4-Q.m.n[3]; bst=None
    for it in range(12):
        nf=rng.choice([0,0,rng.randrange(0,40)]); h=rng.randrange(0,60); r=rng.randrange(0,left)
        A=Q.copy(); k=[0]
        def st(b=0):
            A.step(b|(R if k[0]<r else 0)); k[0]+=1
        for _ in range(nf): st()
        for j,c in enumerate((CR,CR)):
            st(c)
            while A.z.turn: st()
            for _ in range(h if j==0 else 1): st()
        if left-k[0]-nj<14: continue
        while k[0]<left-nj: st()
        B=A.copy(); [B.step(R if i+k[0]<r else 0) for i in range(nj)]
        if bump(B): continue
        c=(abs(B.z.m-.8513)*1500+abs(B.z.cp-.82)*200,nf,h,r,B.z.m,B.z.cp,left-k[0]-nj)
        if bst is None or c<bst: bst=c
    return bst
if __name__=='__main__':
    H=[head_of('full_2.p'),head_of('full_3.p')]; out=[]; n=0; print([(h.m.s,h.z.m,h.z.cp,[round(v,2) for v in h.yaw()]) for h in H]) if seed==1 else 0
    while time.time()-t0<LIM:
        S=mid2(rng.choice(H),rng); n+=1
        if S is None: continue
        b=tail3(S,rng)
        if b: out.append((b[0],b,S.ev,round(S.z.m,3),round(S.z.cp,3),''.join(S.m.s),list(S.log)))
    out.sort(key=lambda o:o[0]); pickle.dump(out[:30],open('ref_%d.p'%seed,'wb')); print(seed,n,len(out))
    for o in out[:3]: print([round(x,3) for x in o[1]],o[2:6])
