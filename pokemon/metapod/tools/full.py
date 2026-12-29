from plan import *
R=0x10; seed=int(sys.argv[1]); rng=random.Random(seed); t0=time.time(); LIM=float(sys.argv[2])
def dashto(S,m,b=R):
    while S.z.m<m: S.step(b)
import itertools
CNT={}
def head():
    S=Sim(); dashto(S,rng.uniform(.10,.36)); order=rng.choice(list(itertools.permutations((0,1,2)))); cr=0
    for i,k in enumerate(order):
        seq=()
        if not cr and S.z.m>.36 and rng.random()<.5: seq=(CR,); cr=1
        for _ in range(rng.choice([0,0,rng.randrange(0,30)])): S.step(R)
        v,S,x=aimthrow(S,k,seq,rng.randrange(40,58),rng.choice([R,R,R,0]),rng=rng,tries=60)
        if v>63: CNT[(order,i)]=CNT.get((order,i),0)+1; return None
        # let the hit happen before the next aim
    S.cr=cr; CNT['ok',order]=CNT.get(('ok',order),0)+1
    if not cr:
        cturns(S,(CR,),R); S.cr=1
        for _ in range(rng.randrange(30,64)): S.step(R)
    return S
def mid(S):
    S=S.copy()
    for _ in range(rng.randrange(0,60)): S.step(R)
    for _ in range(rng.randrange(1)): S.step(R)
    v,Q,x=aimthrow(S,3,(CL,),rng.randrange(36,60),R,rng=rng,tries=60)
    if v>63: return None
    return Q
def tail(S,n4=142,nj=37,want=.8513):
    """dash r steps, turn back, line throw at Metapod 2, zoom. returns list"""
    Q=S.copy(); g=0
    while Q.m.s[3]!='F' and g<40: Q.step(R); g+=1
    if Q.m.s[3]!='F': return None
    left=n4-Q.m.n[3]; out=[]
    lo,hi=0,left-80; best=None
    for it in range(7):
        r=(lo+hi)//2; A=Q.copy()
        for _ in range(max(r,0)): A.step(R)
        A0=A.copy(); cturns(A,(CR,CR)); n=left-r-(A.t-A0.t)-nj-2
        if n<12: hi=r; continue
        B=A.copy()
        for _ in range(n+nj+2): B.step(0)
        e=B.z.m-want
        if best is None or abs(e)<abs(best[0]): best=(e,r,n,B.z.cp,B.z.eye[:])
        if e>0: hi=r
        else: lo=r
        if hi-lo<=1: break
    return best
if __name__=='__main__':
    out=[]; nh=0
    while time.time()-t0<LIM:
        H=head(); nh+=1
        if H is None: continue
        for _ in range(4):
            Mi=mid(H)
            if Mi is None: continue
            b=tail(Mi)
            if b is None: continue
            st=''.join(Mi.m.s); out.append((abs(b[0])*1500+abs(b[3]-.82)*200+200*(st[0] not in 'FL' or st[2] not in 'FL' or st[1] not in 'FL'),b,st,[round(y) for y in Mi.m.y],Mi.ev,round(Mi.z.m,3),round(Mi.z.cp,3),list(Mi.log)))
    out.sort(key=lambda o:o[0]); pickle.dump(out[:30],open('full_%d.p'%seed,'wb')); print(seed,nh,len(out),{str(k):v for k,v in CNT.items() if 'ok' in k}); 
    for o in out[:3]: print(round(o[0],1),o[1],o[2:7])
