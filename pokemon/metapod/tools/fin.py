import sys
from ref import *
from sa import scene,move,at_of,P as PM
from ph import fast
N4=int(os.environ.get('N4','142')); NJ=37
G0=pickle.load(open('/srv/work/GC.p','rb'))[0]
def sc(e,w,p,Q):
    """Q: [(anim,t,y)]*4"""
    s,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,y in Q))
    for k in range(4): move(s,m,k,(PM[k][0],Q[k][2],PM[k][1]),PM[k][2])
    s['_a'][0][...]=s['mats']; e=np.array(e,np.float32); return fast(s,e,at_of(e,w,p),m).total
def pose(l1,l3,j,n4): return [(0,l1%40,2.12),(1,int(j*.5)%40,2.12+9.9*j),(0,l3%40,2.12),(1,int(n4*.5)%40,436.516-2.97*n4)]
def climb(e,Q,w,p,n=60,rng=random,sd=.012):
    b=(sc(e,w,p,Q),w,p)
    for i in range(n):
        s=sd*(1-.7*i/n); y,q=b[1]+rng.gauss(0,s),b[2]+rng.gauss(0,s); v=sc(e,y,q,Q)
        if v>=b[0]: b=(v,y,q)
    return b
W0,P0=G0[3]['w'],G0[3]['p']
def tailrun(S,prm,n4=N4,nj=NJ,full=False):
    """from just after the throw at Metapod 4 to nj+1 steps before the photo"""
    nf,h,r=prm; Q=S.copy(); k=0; g=0
    while Q.m.s[3]!='F' and g<40: Q.step(R); g+=1
    if Q.m.s[3]!='F': return None
    left=n4-Q.m.n[3]
    def st(b=0):
        nonlocal k; Q.step(b|(R if k<r else 0)); k+=1
    for _ in range(nf): st()
    for j,c in enumerate((CR,CR)):
        st(c)
        while Q.z.turn: st()
        for _ in range(h if j==0 else 1): st()
    return Q,left-k,r-k
def Lt(m,k,ahead): # low idle time at the photo
    n=m.n[k]
    if m.s[k]=='L': return int((n+ahead)*.5)%40
    if m.s[k]=='F': return int(max(0,(n+ahead-149))*.5)%40
if __name__=='__main__':
    HS=[(f,i) for f in ('full_1.p','full_2.p','full_3.p','full_4.p') for i in range(3) if i<len(pickle.load(open(f,'rb'))) and pickle.load(open(f,'rb'))[i][0]<90]
    H=[(head_of(*h),h) for h in HS]; out=[]; n=0
    while time.time()-t0<LIM:
        h0,hid=rng.choice(H); S=mid2(h0,rng); n+=1
        if S is None: continue
        b=tail3(S,rng,N4,NJ+1)
        if not b or b[0]>12: continue
        q=tailrun(S,b[1:4])
        if not q: continue
        A,left,rr=q; na=left-NJ-1
        if na<20: continue
        B=A.copy(); bad=0
        for i in range(left):
            B.step(R if i<rr else 0); bad|=bump(B)
        if bad: continue
        e=B.z.eye[:]; Q=pose(Lt(B.m,0,0),Lt(B.m,2,0),NJ,N4)
        if Lt(B.m,1,-NJ) is None or B.m.s[1]!='L' or B.m.n[1]<NJ+3: continue
        v,w,p=climb(e,Q,W0,P0,80,rng); out.append((-v,b,hid,na,rr,[round(x,1) for x in e],(w,p),S.ev,list(S.log)))
    out.sort(key=lambda o:o[0]); pickle.dump(out[:60],open('fin_%d.p'%seed,'wb')); print(seed,n,len(out))
    for o in out[:4]: print(-o[0],[round(x,3) for x in o[1]],o[2:7],[t for t,e in o[7] if e=='throw'])
