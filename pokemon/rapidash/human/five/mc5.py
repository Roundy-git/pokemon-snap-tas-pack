# mc5.py tag seed sigma_frames sigma_aim fix1 secs "dict(bias)": 5-apple plan, random error on every throw, C press and R; photos at 3 moments
from ph import *
tag,seed,ST,SA,FIX=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); SEC=float(sys.argv[6]); B=dict(k2=137,kM=183,k3=229,k4=279,Ek=78,a2=(-.076,.1276),aM=(-.27,-.05),a3=(.945,-.158),a4=(.52,-.2),r3=2,gap=46,ya=.46); B.update(eval(sys.argv[7]) if len(sys.argv)>7 else {})
rng=np.random.RandomState(seed); d=D('m5'+tag,'S0',secs=116); T=time.time(); W=[]
def raw(n,b=''):
    for _ in range(max(0,n)): d.e.step(b,0,0); d.inp.append((b,0,0)); d.k+=1
def w(k,b=''): raw(k-d.k,b)
def to(k,a,b='',g=900,mx=78,sl=30):
    if d.k<k: d.sx=d.sy=0; d.look()
    while d.k<k: d.steer(a[0],a[1],b,mx=mx,sl=sl,gain=g)
def thr(k,L): d.look(); am.append((d.k,round(d.aim[0],3),round(d.aim[1],3))); raw(2,'A')
F=lambda: 0 if B.get('exact') else int(round(ST*rng.randn()))
n=0
while time.time()-T<SEC:
    n1=0 if FIX else max(-1,F()); e=dict(E=F(),t2=F(),tM=F(),t3=F(),t4=F(),r=F(),r2=F()); v=lambda: 0. if B.get('exact') else SA*rng.randn(); am=[]
    d.load('S0'); d.sx=d.sy=0; d.ev=[]
    for i in range(7): d.step('',0,60)
    raw(n1); thr(7,1); raw(3,'C_Left R'); w(B['Ek']+e['E'],'R'); raw(3,'C_Right R'); w(104,'R'); d.look()
    k2=B['k2']+e['t2']; y2,q2=(0.,0.) if B.get('no2') else (v(),v())
    while d.k<k2:
        u=[z for z in d.P if z['o']&0xfffff==0x8d30]; by=math.atan2(u[0]['x']-d.E[0],u[0]['z']-d.E[2]) if u else .84; d.steer(by+B['a2'][0]+y2,B['a2'][1]+q2,'R' if d.k<k2-1 else '',mx=60,sl=10,gain=300)
    thr(k2,2); raw(3,'C_Right R'); w(k2+18,'R')
    kM=max(B['kM']+e['tM'],k2+B['gap']); rr=k2+46+e['r2']; aM=(B['aM'][0]+v(),B['aM'][1]+v()); to(min(kM,rr),aM,'R'); to(kM,aM); thr(kM,3)
    raw(3,'C_Left'); w(kM+20); k3=max(B['k3']+e['t3'],kM+B['gap']); to(k3,(B['a3'][0]+v(),B['a3'][1]+v())); thr(k3,4); raw(max(0,B['r3']+e['r']),'R'); w(k3+16)
    k4=max(B['k4']+e['t4'],k3+B['gap']); d.look(); d.ev=[]; to(k4,(B['a4'][0]+v(),B['a4'][1]+v()),g=300,mx=60); thr(k4,5); d.look(); d.save('M5'+tag); e0=list(d.ev); R=[]; ev=None; ks=d.k
    if B.get('save'): pickle.dump(list(d.inp),open(B['save'],'wb'))
    for kA in [2*((k4+36)//2)+j for j in B.get('J',(0,2,4))]:
        d.load('M5'+tag); d.sx=d.sy=0; d.ev=list(e0)
        while d.k<kA-17: d.steer(B['ya'],-.03,'',mx=75,sl=12,gain=420)
        while d.k<kA: d.step('Z',0,0)
        if ev is None: ev=list(d.ev); s=snap(d)
        raw(2,'Z A'); raw(6,'Z'); R.append((kA,B['ya'],bytes(d.e.rd(0x800B0598,0x3a0))))
    nm='1:%+d C%+d 2:%+d(%+.3f %+.3f) M%d(%.3f %.3f) 3:%d(%.3f %.3f) R%+d 4:%d(%.3f)'%(n1,e['E'],e['t2'],y2,q2,*am[2],*am[3],e['r'],k4,am[4][2])
    W.append(({nm:0},ks,ev,s,R)); pickle.dump(W,open('shm_m%s.p'%tag,'wb')); n+=1
    print('side %.2f p %.4f'%(d.c['lat'],s['p']),flush=True)
    if B.get('once'): break
d.e.close(); print(tag,len(W),'%.0f s'%(time.time()-T))
