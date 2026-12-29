# from flush: throw apple at T1 so it bounces on the head. args tag T1 dup dyaw
from look import *; import bsim2 as bsim, time, pickle, sys
import numpy as np
def plan(T1,want=2):
    best=None
    for up in np.arange(36,60,.5):
        y,a,n=bsim.aim(T1,[bsim.X0,bsim.YH+148.5+bsim.CO+up,bsim.Z0])
        for dy in (0,):
            ys,h=bsim.sim([(T1,y+dy,a,'a')],T1+130); best=max(best or (0,),(len(h),up,y,a,h[:4]))
    r=[]
    for up in np.arange(36,60,.25):
        y,a,n=bsim.aim(T1,[bsim.X0,bsim.YH+148.5+bsim.CO+up,bsim.Z0]); ys,h=bsim.sim([(T1,y,a,'a')],T1+130)
        if len(h)>=best[0]: r.append((up,y,a,h))
    print(len(r),r[0][0],r[-1][0]); return r[len(r)//2]
def aimE(e,pv,tgt):
    d0=np.array(tgt)-np.array(e); n=20.; a=.3
    for _ in range(12):
        d=d0-pv*.5*n; h=math.hypot(d[0],d[2]); a=math.atan2(d[1]+.15*n*(n+1),h); n=h/(25*math.cos(a))
    return math.atan2(d[0],d[2]),a
if __name__=='__main__':
    tag,T1,du,dyw=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); UP=du; pE=[]; E1,PV=pickle.load(open('/tmp/sy/e1.p','rb'))[T1]; hv=bsim.YH+3.3+148.5; CONST=aimE(E1,PV,[bsim.X0+dyw,hv+bsim.CO+UP,bsim.Z0])
    e=Biz(tag,secs=60); t=time.time(); e.step(); e.load('/srv/bz/w/Fd.State'); e.log=[]; f0=None; L=[]; thr=0; ly=None
    IX=IY=0
    fl=bsim.FL0; wait=0
    while time.time()-t<48:
        T=e.w(0x80040CF4)-fl; y,p,E=aimdir(e); s_=scy(e,0); pE.append((T,np.array(E))); pE=pE[-9:]; YW,EL=CONST; ey=wrap(YW-y); ep=EL-p; f=lambda v,K:0 if abs(v)<.0015 else int(max(-70,min(70,v*K+(7 if v>0 else -7)))); b=''; x=0 if abs(ey)<.0028 else -int(math.copysign(max(17,min(70,abs(ey)*250)),ey)); yy=0 if abs(ep)<.0008 else int(math.copysign(max(7,min(70,abs(ep)*230)),ep))
        if not thr and T>=T1-1: b='A'; thr=1; EA=[*E,*((pE[-1][1]-pE[0][1])/(pE[-1][0]-pE[0][0]))]; print(tag,np.round(EA,2)); print('throw at',T,'err',ey,ep,'eye',np.round(E,1),np.round(bsim.eyeT(T),1))
        if thr and T>T1+2: x=yy=0
        e.step(b,x,yy); s=scy(e,0); T=e.w(0x80040CF4)-fl; it=items(e); L.append((T,s['p'],cart(e)[0],it))
        if thr and it and (len(L)<2 or L[-2][0]!=T) and (T-T1)%1==0 and T<T1+75: 
            pass
        if tag[0]=='S' and T>=T1+34: e.save('/srv/bz/w/%s.State'%tag); pickle.dump(list(e.log),open('/srv/bz/w/%s.log'%tag,'wb')); break
        if T>T1+66: break
    pickle.dump((pE,[round(float(q),2) for q in EA]),open('/tmp/sy/pe_%s.p'%tag,'wb')); pickle.dump(L,open('/tmp/sy/r8_%s.p'%tag,'wb')); e.close()
    yy=[(l[0],round(l[1][1],1)) for l in L if l[1][1]]; low=[]; 
    for a,b in zip(yy,yy[1:]):
        if a[0]>44 and a[1]>449 and b[1]<449: low.append(b[0])
    print(tag,'dips start',low); v=[(l[0],l[3][0][2],l[3][0][3]) for l in L if l[3] and T1+10<l[0]<T1+26]; print(tag,'hover',max(q[1] for q in yy))
