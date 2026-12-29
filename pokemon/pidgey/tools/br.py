from pg import *
import random
tag,seed,secs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(seed*77+hash(tag)%1000); ty,tp=2.974+random.uniform(-.006,.006),.348+random.uniform(-.012,.012)
t0=time.time(); e=Biz('b%s%d'%(tag,seed),secs=secs+30); e.load('/srv/bz/w/%s_1380.State'%tag); e.c={}; e.log=[]; n=1380; sx=sy=0.; PRE=1444
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1],g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
f=lambda v:0 if abs(v)<.0014 else math.copysign(min(50,14+max(0,abs(v)-.004)*150),v)
while n<PRE:
    n+=1; e.c={}; y,p=cur()
    if n>1392 and n%2==1:
        x=f((y-ty+math.pi)%(2*math.pi)-math.pi); yy=f(tp-p)
        sx=x if abs(x)<abs(sx)<22 else sx+max(-10,min(10,x-sx)); sy=yy if abs(yy)<abs(sy)<22 else sy+max(-10,min(10,yy-sy))
    e.step('',round(sx),round(sy))
S='/srv/bz/w/br_%s_%d.State'%(tag,seed); e.save(S); base=list(e.log); ph0=e.rd(PH,20*0x3a0); out=[]
e.c={}; print('pre',cur(),round(time.time()-t0,1))
while time.time()-t0<secs:
    T0=random.choice((1468,1469,1469,1470)); pd=1482-T0
    if T0+pd not in (1480,1481,1482,1483,1484): continue
    a=[random.choice((0,0,13,14,15,16,-13,-14,-15,-16)) for _ in range(2)]; k=[random.randrange(2,12) for _ in range(2)]; s0=[random.randrange(1445,1456) for _ in range(2)]
    e.load(S); e.c={}; e.log=list(base); n=PRE; rec=None
    while n<T0+pd+6:
        n+=1; x=[a[i] if s0[i]<=n<s0[i]+k[i] else 0 for i in (0,1)]
        b=''
        if T0<=n<T0+3: b='A'
        if n>=T0+1: b=(b+' Z').strip()
        if n>=T0+pd-1: b='Z'
        if n>=T0+pd: b='Z A'
        if n>T0+pd+2: b='Z'
        e.step(b,*x)
        if n>=T0+pd:
            e.c={}; c=e.rd(PH,20*0x3a0)
            if c!=ph0: i=next(i for i in range(20) if c[i*0x3a0:(i+1)*0x3a0]!=ph0[i*0x3a0:(i+1)*0x3a0]); rec=c[i*0x3a0:(i+1)*0x3a0]; break
    if rec: out.append((rec,(tag,seed,T0,pd,a,k,s0),list(e.log)))
e.close()
from sim import prun
R=[r['score'] for r in prun([o[0] for o in out])]; L=sorted(zip(R,out),key=lambda r:-r[0]); pickle.dump(L[:20],open('br_%s_%d.p'%(tag,seed),'wb'))
print(tag,seed,len(out),'shots; top',[(r,o[1][2:],round(struct.unpack('>f',o[0][16:20])[0],1)) for r,o in L[:5]]); 
from collections import defaultdict
D=defaultdict(list); [D[o[1][2:4]].append(r) for r,o in L]; print({k:(max(v),len(v),sum(x>5600 for x in v)) for k,v in D.items()})
