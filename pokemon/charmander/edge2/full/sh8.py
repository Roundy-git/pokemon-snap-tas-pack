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
SG=float(ARG[3]) if len(ARG)>3 else .004
prev=sorted([r for f in __import__('glob').glob('s5_%s_*.p'%n) for r in pickle.load(open(f,'rb'))],key=lambda r:-r[0])[:6]; print('from',[(p[0],np.round(p[2],4).tolist()) for p in prev[:3]])
B_=[]
def flush():
    for q,o in zip(B_,prun([q[1] for q in B_],n=1)): R.append((o['score'],q[3],q[0],q[4],o['clr'][:6],o['tot'][:6],q[2],q[1],o,(0,)))
    B_.clear(); R.sort(key=lambda r:-r[0]); print('%.0fs'%(time.time()-t0),len(R),[(r[0],r[2][2],r[2][3]) for r in R[:5]],flush=True)
while time.time()-t0<secs:
    if rng.random()<.6: C=sorted(R+prev,key=lambda r:-r[0])[:8]; c=rng.choice(C)[2]
    else: c=rng.choice(prev)[2]
    lead=max(20,min(33,c[2]+rng.choice([-2,-1,0,0,1,2]))); d=c[3]-1  # keep the press step
    Tz=c[3]-c[2]; Tz=Tz+rng.choice([0,0,-1,1]); Ts=c[3]+rng.choice([0,0,0,-1,1])
    y=c[0]+rng.gauss(0,SG); p=c[1]+rng.gauss(0,SG*.8); b,inp,Tr=shot(y,p,Tz,Ts); e,at,*_=lib.view_of(b); B_.append(((y,p,Ts-Tz,Ts),b,inp,Tr,yp(e,at)))
    if len(B_)>=8: flush()
if B_: flush()
P.e.close(); R.sort(key=lambda r:-r[0]); print(n,'TOP',[(r[0],r[1],r[8]['size'] if 'size' in r[8] else 0,r[8]['same']) for r in R[:6]]); pickle.dump(R[:20],open('s5_%s_%d.p'%(n,seed),'wb'))
