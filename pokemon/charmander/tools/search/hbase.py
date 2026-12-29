from drv import *
import os,random
from run7 import snap,back,value
# lot9.py TAG I OUT SECS SEED K NEED (K = which plan, 0 = best) : many real throws of the LAST apple around the best plan; every good state is saved with its inputs
tag,I,out,secs,seed=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),int(sys.argv[5]); kk=int(sys.argv[6]) if len(sys.argv)>6 else 0
t0=time.time(); rng=random.Random(seed); inp,lt=pickle.load(open('%s_%d.p'%(tag,I),'rb'))[:2]; st='/srv/bz/w/%s_%d.State'%(tag,I)
r=distinct([x for x in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if x[1]],kk+1)[-1]; a=r[1][0]; rest=r[1][1:]; T0=int(a[0]); print(round(r[0]),r[1])
P=L('lo%s%d'%(tag,seed),st,secs+90); P.inp=list(inp); P.lt=lt; [P.step() for _ in range(6)]; P.settle(14); PX=.00433
def turn(P,yaw,pit,T):
    """smooth swing, then close the last cursor pixels with small nudges (stick below ~16 does nothing)"""
    px=py=0
    while P.T()<T:
        if DBG: print(P.T(),np.round(aim(P.e)[1:],3),P.inp[-1])
        E,y,p=aim(P.e); dy,dq=wr(yaw-y),pit-p
        if max(abs(dy),abs(dq))<.035:
            return
        x=max(-72,min(72,-dy*900)); v=max(-72,min(72,dq*900)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
        P.step('',int(x) if abs(x)>=16 else (int(math.copysign(20,-dy)) if abs(dy)>.006 else 0),int(v) if abs(v)>=12 else (int(math.copysign(14,dq)) if abs(dq)>.006 else 0))
DBG=False
def stick(c_,k): I,f0,Y=c_; return ('',(-17 if I>0 else 17) if k<abs(I) else 0,-Y if k>=f0 else 0)
def corr(Y): return .0061 if Y>=20 else .002
pl=[r_ for r_ in pickle.load(open('%s_%d.pool'%(tag,I),'rb')) if r_[1] and len(r_[1])==1]; pm_=max(r_[0] for r_ in pl); PL=[r_[1][0] for r_ in pl if r_[0]>pm_-70]
near='/srv/bz/w/lo%d.State'%os.getpid(); start=snap(P); st1='/srv/bz/w/ls%d.State'%os.getpid(); P.e.save(st1); S=[]; thrown=set(); nr=0; best=0; rnd_=0; PY,PP=.00433,.0042; NEED=float(sys.argv[7]) if len(sys.argv)>7 else 6600; RT=[]; BY=.045; OFF=[]
for dly in [int(x) for x in sys.argv[8].split(',')]:
    back(P,st1,start); turn(P,a[1]+BY,a[2]-.045,T0-11) if dly==0 else ([P.step() for _ in range(dly)],turn(P,a[1]+BY,a[2]-.045,T0-11)); P.settle(14); base=capS(P); base[0]['p']-=.00014; y0,p0=aim(P.e)[1:]
    pickle.dump((base.tobytes(),y0,p0,T0,a,dly),open('hb_%s_%d.p'%(tag,dly),'wb')); print(tag,dly,'T',base[0]['T'],'p',float(base[0]['p']),'aim',round(y0,4),round(p0,4),'plan',round(value(base,tuple(a),[])),flush=True)
P.e.close()
