from T import *
import pickle
# chase one Cloyster with items through its whole flight; compare with its fixed path
w=int(sys.argv[1]); key,start,btns=[(1,'B1_106_161','AB'),(2,'D3_106_161_116','BA'),(3,'C3_106_161_116','AB')][w]; g=G('w%d'%w,112)
ev=dict(pickle.load(open('st/%s.p'%('C3_106_161_116'),'rb'))[2]); g.load(start); g.ev=dict(ev); px=py=0; i=0; last=-99; nth=0; hits=[]; pv=None; ref=None; mx=0; h=[]; ob=None
from path import PA
def P(k): return PA[key-1].at(k)
tend=time.time()+98; gone=None; run=[]
while time.time()<tend and i<620:
    m=next((q for q in g.mons() if q['o']==ev[key][2] or (key==1 and q['id']==91)),None)
    k=g.T-ev[key][0]
    if m is None:
        if k>60: gone=k; break
        g.step(''); i+=1; continue
    E,y,p=aim(g.e); lead=int(math.dist(E,(m['x'],m['y'],m['z']))/27); q=P(min(500,k+lead)); d=(q[0]-E[0],q[1]+133-E[1],q[2]-E[2]); H=math.hypot(d[0],d[2]); ty=math.atan2(d[0],d[2]); tp=math.atan2(d[1],H)+.14*H/700
    ey,ep=wr(ty-y),min(.78,tp)-p
    if i-last>=48 and abs(ey)<.06 and abs(ep)<.06 : g.step(btns[nth%2]); nth+=1; last=i; px=py=0
    else: px,py=drive(px,py,ey,ep,cap=80); g.step('',px,py)
    i+=1; m=next((q for q in g.mons() if q['o']==m['o']),None)
    if m:
        k=g.T-ev[key][0]; b=P(min(519,max(0,k))); dev=min(math.dist((m['x'],m['y'],m['z']),P(max(0,min(519,k+j)))) for j in(-1,0,1)); mx=max(mx,dev); a=wr(m['yaw']-k*math.pi/60)
        if pv is not None:
            da=wr(a-pv[1])/max(1,k-pv[0]) if k!=pv[0] else 0
            on=abs(a-pv[2])>.35 if len(run)==0 else True
        run.append((k,round(a,2),round(m['y']),round(dev,1))); pv=(k,a,pv[2] if pv else a)
# hit onsets: extra spin starts
A=[]; busy=-99
for (k0,a0,_,_),(k1,a1,_,_) in zip(run[::4],run[4::4]):
    if abs(wr(a1-a0))>.2 and k0>busy+6: A.append(k0)
    if abs(wr(a1-a0))>.2: busy=k0
print('Cloyster',key,'throws',nth,'spin periods starting at flight step',A,'max distance from normal path %.1f'%mx,'gone at',gone,'normal',{1:485.6,2:432.5,3:429.4}[key],'ys',[r[2] for r in run[::40]],flush=True); g.e.close()
