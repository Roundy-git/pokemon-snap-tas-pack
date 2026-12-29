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
j=0
while time.time()-t0<secs:
    r=opts[(j+seed)%len(opts)]; j+=1; T=r[1]; lead=rng.randint(22,31); Tz=T+2-lead; Ts=T+rng.choice([1,2,3]); g=[r[2],r[3]]; tr=[]
    for it in range(4):
        if time.time()-t0>secs: break
        b,inp,Tr=shot(g[0],g[1],Tz,Ts); o=prun([b],n=1)[0]; e,at,*_=lib.view_of(b); m=lib.mons_of(b)[:6]; a=yp(e,at)
        s,me=lib.compose(2,4,m,e); B=search.best_aim(s,me,e,seeds=[a]); R.append((o['score'],Tr,(g[0],g[1],lead,Ts),a,o['clr'][:6],o['tot'][:6],inp,b,o,B)); tr.append((o['score'],B[0],round(B[1]-a[0],4),round(B[2]-a[1],4)))
        if o['score']>=B[0]-10 and it: break
        if B[0]<6650: break
        g[0]+=B[1]-a[0]; g[1]+=B[2]-a[1]
    print('%.0fs'%(time.time()-t0),'T%d lead %d Ts %d'%(T,lead,Ts),tr,'eye',np.round(e,1),flush=True)
P.e.close(); R.sort(key=lambda r:-r[0]); print(n,'TOP',[(r[0],r[1],r[9][0],r[8]['same']) for r in R[:6]]); pickle.dump(R[:20],open('s5_%s_%d.p'%(n,seed),'wb'))
