# mc3.py tag seed sf sa secs "dict": THREE apples: 7, k2 (hit left), k3 (bounce 1 middle, bounce 2 right+left). random errors; photos at several moments
from ph import *; from shm import plan
tag,seed,ST,SA,SEC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); B=dict(d1=0,d2=-4,k3=230,a3=(1.155,-.24),r3=2,ya=.46,KA=(312,314,316,318),e1=0); B.update(eval(sys.argv[6]) if len(sys.argv)>6 else {})
rng=np.random.RandomState(seed); d=D('m3'+tag,'S0',secs=116); T=time.time(); W=[]
def raw(n,b=''):
    for _ in range(max(0,n)): d.e.step(b,0,0); d.inp.append((b,0,0)); d.k+=1
def rawin(P):
    for b,x,y in P: d.e.step(b,int(x) if abs(x)>=6 else 0,int(y) if abs(y)>=6 else 0); d.inp.append((b,int(x),int(y))); d.k+=1
V=B.get('list') or [None]*99
for v in V:
    if time.time()-T>SEC: break
    P_=dict(B); P_.update(v or {}); ex=v is not None; F=lambda: 0 if ex else int(round(ST*rng.randn())); G_=lambda: 0. if ex else SA*rng.randn()
    n1=F() if B['e1'] else 0; n1=max(-1,n1); n2,n3,nr=F(),F(),F(); y3,q3=G_(),G_()
    d.load('S0'); d.sx=d.sy=0; d.ev=[]; P=plan(d1=P_['d1']+n1,d2=P_['d2']+n2); rawin(P[:P_.get('n0',200)]); d.sx=d.sy=0; d.look(); d.ev=[]
    k3=P_['k3']+n3
    while d.k<k3: d.steer(P_['a3'][0]+y3,P_['a3'][1]+q3,'',mx=78,sl=30,gain=900)
    a3=tuple(d.aim); raw(2,'A'); raw(max(0,P_['r3']+nr),'R'); raw(k3+12-d.k); d.look(); d.ev=[]
    while d.k<270: d.steer(P_['ya'],-.03,'',mx=40,sl=5,gain=200)
    d.save('M3'+tag); e0=list(d.ev); R=[]; ev=None; ks=d.k
    for kA in P_['KA']:
        d.load('M3'+tag); d.sx=d.sy=0; d.ev=list(e0)
        while d.k<kA-18: d.steer(P_['ya'],-.03,'',mx=60,sl=8,gain=300)
        while d.k<kA: d.step('Z',0,0)
        if ev is None: ev=list(d.ev); s=snap(d)
        raw(2,'Z A'); raw(6,'Z'); R.append((kA,P_['ya'],bytes(d.e.rd(0x800B0598,0x3a0))))
    W.append(({'1:%+d 2:%+d 3:%d(%.3f %.3f) R%+d %s'%(P_['d1']+n1,P_['d2']+n2,k3,*a3,P_['r3']+nr,''):0},ks,ev,s,R)); pickle.dump(W,open('shm_3%s.p'%tag,'wb'))
d.e.close(); print(tag,len(W),'%.0f s'%(time.time()-T))
