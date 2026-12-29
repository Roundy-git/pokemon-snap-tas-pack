# mc.py tag seed sigma_frames sigma_aim policies : whole TAS strategy with random errors on every throw, photo records at 3 moments
from ph import *; from shg import plan as pl0
plan=lambda **k: pl0(st=70,fr=6,**k)
tag,seed,ST,SA=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); POL=sys.argv[5].split(','); BIAS=eval(sys.argv[6]) if len(sys.argv)>6 else {}
rng=np.random.RandomState(seed); d=D('mc'+tag,'S0',secs=116); T=time.time(); W=[]; Q=plan(); A4=None; N=('',0,0)
while time.time()-T<float(sys.argv[7] if len(sys.argv)>7 else 62):
    r=lambda s: int(round(s*rng.randn())); n1,n2,n3,n4,nr=r(ST),r(ST),r(ST),r(ST),r(ST); y3,q3,y4,q4=SA*rng.randn(4)
    d1=BIAS['D1'] if 'D1' in BIAS else max(-1,n1+BIAS.get('d1',0)); P=plan(d1=d1,d2=n2); d.load('S0'); d.sx=d.sy=0; d.ev=[]
    if A4 is None:
        for b,x,y in Q[:278]: d.step(b,x,y)
        A4=tuple(d.aim); print('last apple aim',A4); d.load('S0'); d.sx=d.sy=0; d.ev=[]
    for b,x,y in P[:216]: d.step(b,x,y)
    k3=230+n3+BIAS.get('k3',0)
    while d.k<k3: d.steer(1.163+y3+BIAS.get('y3',-.02),-.24+q3+BIAS.get('q3',0),'',mx=75,gain=300)
    d.step('A',0,0); d.step('A',0,0); nR=max(0,2+nr)
    for i in range(nR): d.step('R',0,0)
    while d.k<244: d.step('',0,0)
    while d.k<266: d.step(*Q[d.k])
    d.save('MC'+tag); evb=list(d.ev)
    for pol in POL:
        k4=max(278+n4+(n2 if pol=='hit' else 0)+BIAS.get('k4',0),k3+47); d.load('MC'+tag); d.sx=d.sy=0; d.ev=list(evb)
        while d.k<k4: d.steer(A4[0]+y4,A4[1]+q4,'',mx=60,gain=250)
        d.step('A',0,0); d.step('A',0,0); d.save('MD'+tag); e0=list(d.ev); R=[]; ev=None; ks=d.k
        for kA in [2*int(round((k4+j)/2)) for j in (36,38,40)]:
            d.load('MD'+tag); d.sx=d.sy=0; d.ev=list(e0)
            while d.k<kA-17: d.steer(.46,-.03,'',mx=75,sl=12,gain=420)
            while d.k<kA: d.step('Z',0,0)
            if ev is None: ev=list(d.ev); s=snap(d)
            d.step('Z A',0,0); d.step('Z A',0,0)
            for i in range(6): d.step('Z',0,0)
            R.append((kA,.46,bytes(d.e.rd(0x800B0598,0x3a0))))
        W.append(({'%s 1:%+d 2:%+d 3:%+d(%+.3f %+.3f) R%+d 4:%+d'%(pol,d1,n2,n3,y3,q3,nr,n4):0},ks,ev,s,R)); pickle.dump(W,open('shm_m%s.p'%tag,'wb'))
d.e.close(); print(len(W))
