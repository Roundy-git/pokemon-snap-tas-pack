# pre1.py worlds seed secs : random starts where one Vulpix is knocked over EARLY while the other two are not startled
from rl2 import *
import collections
wfs,seed,secs=sys.argv[1].split(','),int(sys.argv[2]),float(sys.argv[3]); rg=random.Random(seed); W=[ldw(f) for f in wfs]; t0=time.time(); N=0; O=[]; H=0; cnt=collections.Counter()
for w in W: w.nrand=0
def rA(k): return (rg.choice([0,0,0,0,0,0,1,2]),rg.randint(8,50),rg.randint(-80,80),rg.randint(-80,80),k,0,rg.choice([0,0,rg.randint(0,60)]))
DN=(FALL,LIE,GETUP)
def ev(w,acts):
    z=cpw(w)
    for a in acts[:-1]:
        if not AL.doact(co.c,C.byref(z),C.byref(Act(*a))): return None
        if any(v.st in DN for v in z.v): return None
    if z.nrand or not AL.doact(co.c,C.byref(z),C.byref(Act(*acts[-1]))): return None
    y=cpw(z); h=-1; best=1e9
    d=1e9
    for t in range(260):
        VL.wstep(co.c,C.byref(y),0,0,0)
        if h<0:
            for i in range(3):
                if y.v[i].st==FALL: h=t; k=i
            for q in range(8):
                if y.it[q].state>0 and y.it[q].kind==0xA2: d=min([d]+[math.dist((v.x,v.y+36,v.z),y.it[q].pos[:]) for v in y.v])
            if t>75 and h<0: return ('m',d)
        else:
            if t==h+2 and any(v.st==GHIT for i,v in enumerate(y.v) if i!=k): return ('s',0)
            if y.c.blk+y.c.m>3.4 or y.v[k].st not in DN: break
            if t-h>=60: best=min(best,abs(y.v[k].pd-270))
    return ('h',best,h,k,z)
while time.time()-t0<secs:
    iw=rg.randrange(len(W)); w=W[iw]; a=[rA(0x8000) for _ in range(rg.choice([0,0,1,1,1,2]))]+[rA(0x4000)]; N+=1; r=ev(w,a); c=1e9
    # climb toward a hit
    for _ in range(60):
        if r and r[0]=='h': break
        dcur=r[1] if r and r[0]=='m' else 1e9
        b=list(a); x=list(b[-1]); x[2]=max(-80,min(80,x[2]+round(rg.gauss(0,18)))); x[3]=max(-80,min(80,x[3]+round(rg.gauss(0,18)))); x[1]=max(8,x[1]+rg.choice([-3,0,0,3])); b[-1]=tuple(x); r2=ev(w,b)
        if r2 and (r2[0]=='h' or (r2[0]=='m' and r2[1]<=dcur)): a,r=b,r2
    cnt[r and r[0]]+=1
    if r and r[0]=='h':
        H+=1
        if r[1]<25:
            z=r[4]; O.append((wfs[iw],a,r[3],r[2],r[1])); cnt['good%d'%r[3]]+=1
pickle.dump(O,open('/srv/v/e/pre_%d.p'%seed,'wb')); print(seed,N,cnt)
