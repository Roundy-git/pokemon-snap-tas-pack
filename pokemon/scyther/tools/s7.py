# sweep apple aims from one Biz: args tag T1 "[(up,dx),...]"
import sys,os
from look import *; import bsim2 as bsim,time,pickle,numpy as np
from s2 import aimE
tag=sys.argv[1]; T1=int(sys.argv[2]); V=eval(sys.argv[3]); fl=bsim.FL0; E1,PV=pickle.load(open('e1.p','rb'))[T1]; hv=bsim.YH+151.8
f=np.array([math.sin(-2.905),0,math.cos(-2.905)]); rt=np.array([-f[2],0,f[0]])
def ctl(e,YW,EL):
    y,p,E=aimdir(e); ey=wrap(YW-y); ep=EL-p; return (0 if abs(ey)<.0028 else -int(math.copysign(max(17,min(60,abs(ey)*250)),ey)),0 if abs(ep)<.0008 else int(math.copysign(max(7,min(60,abs(ep)*230)),ep)),ey,ep)
def con(up,dx): t=np.array([bsim.X0,hv+bsim.CO+up,bsim.Z0])+rt*dx; return aimE(E1,PV,t)
class SC:
    # slew limited aim; yaw stick only has 3 useful sizes, so small corrections are 17s held for a few frames
    def __init__(s,sl=8,lx=56,ly=52): s.x=s.y=0; s.sl=sl; s.lx=lx; s.ly=ly
    def __call__(s,e,YW,EL,fine=True):
        y,p,E=aimdir(e); ey=wrap(YW-y); ep=EL-p; dz=.0028 if fine else .011
        x=0 if abs(ey)<dz else -int(math.copysign(max(17,min(s.lx,abs(ey)*250)),ey)); yy=0 if abs(ep)<(.0008 if fine else .004) else int(math.copysign(max(7,min(s.ly,abs(ep)*230)),ep))
        g=lambda c,t: t if abs(t)<=17 and abs(c)<=17 else c+max(-s.sl,min(s.sl,t-c))
        s.x=g(s.x,x); s.y=g(s.y,yy); return int(s.x),int(s.y),ey,ep
if __name__=='__main__':
    e=Biz(tag,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/Fd.State'); e.log=[]
    c=con(48.5,0); sc=SC()
    while e.w(0x80040CF4)-fl<T1-16: x,y,_,_=sc(e,*c,fl+T1-30<e.w(0x80040CF4)); e.step('',x,y)
    e.save('/srv/bz/w/P%s.State'%tag); base=list(e.log)
    rej=0
    seen=set(); tg=0; off=[4,0]; tr=0; TGT=eval(sys.argv[3])
    for _ in range(200):
        if tg>=len(TGT): break
        v=(TGT[tg][0]+off[1],TGT[tg][1]+off[0])
        if _: v=(v[0],v[1])
        if time.time()-t>46: break
        e.load('/srv/bz/w/P%s.State'%tag); e.log=[]; c=con(*v); sc=SC(); sc.x,sc.y=base[-1][1:]; thr=0; d=[]; last=hv; sv=0
        while 1:
            T=e.w(0x80040CF4)-fl
            if thr: x=y=0; b=''
            else:
                x,y,ey,ep=sc(e,*c); b=''
                if T>=T1-1: b='A'; thr=1; x=y=0; er=(round(ey,4),round(ep,4)); E_=np.array(aimdir(e)[2]); ef=(round(v[1]+ey*420+float((E_-E1)@rt)*0,1),round(v[0]-ep*420,1),np.round(E_-E1,1).tolist())
                if thr and not(-1.6<ef[0]<2.2 and 47.8<ef[1]<49.7): break
            e.step(b,x,y); h=scy(e,0)['p'][1]; T=e.w(0x80040CF4)-fl
            if last>hv-1 and h<hv-1 and thr: d.append(T)
            last=h
            if T>T1+2 and not sv: sv=1; nm='%s_%g_%g'%(tag,v[0],v[1]); e.save('/srv/bz/w/%s.State'%nm); lg=list(e.log)
            if T>T1+94 or (T>T1+62 and len(d)<2): break
        if not sv:
            rej+=1; tr+=1; off[0]+=max(-4,min(4,TGT[tg][1]-ef[0]))*.7+.3*(-1)**tr; off[1]+=max(-2,min(2,TGT[tg][0]-ef[1]))*.7
            if tr>7: tr=0; tg+=1
            continue
        tg+=1; tr=0
        if len(d)>=3: pickle.dump(base+lg,open('/srv/bz/w/%s.log'%nm,'wb'))
        else: os.remove('/srv/bz/w/%s.State'%nm)
        print(tag,T1,v,ef,d,flush=True)
    print('rej',rej); e.close()
