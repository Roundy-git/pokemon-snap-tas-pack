from drv import *
import os,random
from run7 import snap,back,value
# lot.py TAG I OUT SECS SEED [k] : many real throws of the LAST apple around the best plan; every good state is saved with its inputs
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
DBG=seed==40; gy,gp_=rng.gauss(0,.01)+.045,rng.gauss(0,.008)-.015; turn(P,a[1]+gy,a[2]+gp_-.03,T0-11); print('wanted',round(a[1]+gy,3),round(a[2]+gp_,3),'have',np.round(aim(P.e)[1:],3),'T',P.T()); P.settle(14); base=capS(P); near='/srv/bz/w/lo%d.State'%os.getpid(); P.e.save(near); z=snap(P); b0=len(P.inp); tr=[]
while P.T()<T0+13: P.step(); E,y,p=aim(P.e); tr.append((P.T()-int(P.done),y,p))
y0,p0=tr[4][1:]; ci,cj=round(wr(a[1]-y0)/PX),round((a[2]-p0)/PX); print('aim off',ci,cj)
def stick(c_,k): I,f0,Y=c_; return ('',(-25 if I>0 else 25) if k<abs(I) else 0,-Y if k>=f0 else 0)
def path(g,n):
    for k in range(n): P.step(*stick(g,k))
# the low aim only exists while the stick is held down: sideways nudges first, then hold down and let go of the apple mid-push
R=[]; cr.X.thr if 0 else 0
while time.time()-t0<secs:
    I=ci+rng.randint(-5,5); f0=rng.randint(4,26); m=rng.randint(0,10); Y=rng.choice([14,22,40]); c_=(I,f0,Y); n=max(f0+m,abs(I)+5); back(P,near,z); A_=[]
    for k in range(n): P.step(*stick(c_,k)); E,y,p=aim(P.e); A_.append((P.T(),P.done,y,p))
    T=P.T()-int(P.done); dn=P.done
    if T<lt+46: continue
    P.step('A'); E,y1,p1=aim(P.e); tA=P.T()
    while P.T()<T+2: P.step()
    P.settle(14); c=capS(P); na=int(c[0]['na'])-1; y,p=A_[-1][2:]
    out=[]
    for sh in (0,-1):
        q=base.copy(); AN.dothr(vp(q),arr([(T+sh,y,p)]).ctypes.data_as(dp)); cr.run(q,int(c[0]['T'])-int(q[0]['T'])); nb=min(range(len(q[0]['a'])),key=lambda k:np.abs(q[0]['a'][k]['p']-c[0]['a'][na]['p']).sum() if q[0]['a'][k]['on'] else 1e9); out.append((c[0]['a'][na]['p']-q[0]['a'][nb]['p'],c[0]['a'][na]['v']-q[0]['a'][nb]['v']))
    R.append(dict(T=T,dn=dn,tA=tA,c=c_,n=n,A=A_,y=y,p=p,y1=y1,p1=p1,out=out,v=c[0]['a'][na]['v'].copy()))
P.e.close(); pickle.dump(R,open('cal4_%s.pk'%tag,'wb')); print(len(R))
