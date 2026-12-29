# sh5.py STATE SECS SEED : real photos with feedback. After each photo, read the aim the game used and the best aim for exactly that crowd and eye, and correct
import sys; sys.path[:0]=['/srv/sim/c']; ARG=sys.argv[1:]; sys.argv=['x','1']
from chk import *
from photo import *
import random
n,secs,seed=ARG[0],float(ARG[1]),int(ARG[2]); t0=time.time(); x=pickle.load(open(n+'.p','rb')); st='/srv/bz/w/%s.State'%n; P=L('s5'+n+str(seed),st,secs+60); rng=random.Random(seed); R=[]
opts=[r for r in x[5] if r[0]>x[5][0][0]-60]
def steer(P,yaw,pit,Tz,T1):
    px=py=0
    while P.T()<T1:
        k=P.T()-Tz; y,p=view_(P)
        if k<9: P.step('Z'); continue
        ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; X=max(-70,min(70,ex*.5)); V=max(-70,min(70,ey*.5)); X=max(px-12,min(px+12,X)); V=max(py-12,min(py+12,V)); px,py=X,V
        P.step('Z',int(X) if abs(X)>=7 else 0,int(V) if abs(V)>=7 else 0)
def shot(yaw,pit,Tz,Ts):
    P.e.load(st); P.inp=list(x[0]); P.lt=x[1]; P.pe=None; P.e.vrh=[]; P.fr=[]; prep(P,yaw,pit,Tz); steer(P,yaw,pit,Tz,Ts); T=P.T(); P.step('Z A'); P.step('Z A'); inp=list(P.inp)
    for _ in range(6): P.step('Z')
    return bytes(P.e.rd(0x800B0598,0x3a0)),inp,T
def yp(e,at): d=np.array(at)-np.array(e); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
j=0; TOP=0
q0='/srv/bz/w/s5%d.State'%os.getpid()
def near(yaw,pit,Tz,Tq): P.e.load(st); P.inp=list(x[0]); P.lt=x[1]; P.pe=None; P.e.vrh=[]; P.fr=[]; prep(P,yaw,pit,Tz); steer(P,yaw,pit,Tz,Tq); P.e.save(q0); return list(P.inp)
def fin_(I0,yaw,pit,Tz,Ts,jx):
    P.e.load(q0); P.inp=list(I0); steer(P,yaw,pit,Tz,Ts-jx[2])
    for k in range(jx[2]):
        P.step('Z',jx[0] if k==0 else 0,jx[1] if k==0 else 0)
    T=P.T(); P.step('Z A'); P.step('Z A'); inp=list(P.inp)
    for _ in range(6): P.step('Z')
    return bytes(P.e.rd(0x800B0598,0x3a0)),inp,T
while time.time()-t0<secs:
    r=opts[(j+seed)%len(opts)]; j+=1; T=r[1]; lead=rng.randint(22,31); Tz=T+2-lead; Ts=T+rng.choice([1,2,3]); g=[r[2],r[3]]
    for it in range(4):
        I0=near(g[0],g[1],Tz,Ts-9); b,inp,Tr=fin_(I0,g[0],g[1],Tz,Ts,(0,0,1)); e,at,*_=lib.view_of(b); m=lib.mons_of(b)[:6]; a=yp(e,at)
        if it==0: s,me=lib.compose(2,4,m,e); B=search.best_aim(s,me,e,seeds=[a])
        if B[0]<TOP-30: break
        dy,dp=B[1]-a[0],B[2]-a[1]; Q=[((g,),b,inp,Tr,a)]
        if abs(dy)<.012 and abs(dp)<.012:
            for k in range(14):
                sx=-dy/.0003125+rng.gauss(0,6); sy=dp/.0001875+rng.gauss(0,9); jx=(int(max(-70,min(70,sx))) if abs(sx)>=7 else 0,int(max(-70,min(70,sy))) if abs(sy)>=7 else 0,rng.choice([2,3]))
                b_,i_,T_=fin_(I0,g[0],g[1],Tz,Ts,jx); Q.append((jx,b_,i_,T_,yp(*lib.view_of(b_)[:2])))
        for (jx,b_,i_,T_,a_),o in zip(Q,prun([q[1] for q in Q],n=1)): R.append((o['score'],T_,(g[0],g[1],lead,Ts,jx),a_,o['clr'][:6],o['tot'][:6],i_,b_,o,B))
        R.sort(key=lambda r:-r[0]); TOP=max(TOP,B[0]); print('%.0fs T%d lead %d Ts %d'%(time.time()-t0,T,lead,Ts),'shared best',B[0],'off %.4f %.4f'%(dy,dp),'top',[q[0] for q in R[:4]],flush=True)
        if len(Q)>1 or time.time()-t0>secs: break
        g[0]+=dy; g[1]+=dp
P.e.close(); os.remove(q0); print(n,'TOP',[(r[0],r[1],r[9][0],r[8]['same']) for r in R[:6]]); pickle.dump(R[:30],open('s5_%s_%d.p'%(n,seed),'wb'))
