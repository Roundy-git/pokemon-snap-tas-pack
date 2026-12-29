# from T122: throw ball at Tb, zoom, aim, shoot at Tp. args tag Tb by tp ox oy
from look import *; import sys; _a=sys.argv; sys.argv=['x','q','65','[]']; from s2 import aimE; from s7 import SC; sys.argv=_a; import bsim2 as bsim,time,pickle,sys,numpy as np
def go(e,Tb,by,Tp,ox,oy,shot=None,fl=bsim.FL0,st='S1',log=False,tilt=0):
    e.load('/srv/bz/w/%s.State'%st); e.c={}; e.log=[]; L=[]; thr=0;tk=0; n=0; zin=0
    HV=bsim.YH+151.8; Tn=e.w(0x80040CF4)-fl; E0=np.array(aimdir(e)[2]); pv=bsim.eyeT(Tb)-bsim.eyeT(Tb-1); YW,EL=aimE(E0+bsim.eyeT(Tb)-bsim.eyeT(Tn),pv,[bsim.X0,HV+bsim.CO+by,bsim.Z0])
    sc=SC(); zx=zy=0
    while True:
        T=e.w(0x80040CF4)-fl; y,p,E=aimdir(e); b='';x=yy=0; s=scy(e,0)
        if not thr:
            x,yy,ey,ep=sc(e,YW,EL,T>=Tb-22)
            if T>=Tb-1: b='B'; thr=1; r_e=(round(ey,4),round(ep,4)); x=yy=0
        else:
            b='Z'; zin+=1
            if e.w(0x80382C30) and zin>8:
                ay,ap,Ev=ang(e); c=[s['p'][0]-Ev[0],HV-dep+95-Ev[1],s['p'][2]-Ev[2]]; Lc=math.sqrt(sum(v*v for v in c))
                wy=math.atan2(c[0],c[2])+ox; wp=math.asin(c[1]/Lc)+oy; ey=wrap(wy-ay); ep=wp-ap
                x=0 if abs(ey)<.003 else -int(math.copysign(max(8,min(80,abs(ey)/.0003125*.5)),ey)); yy=0 if abs(ep)<.002 else int(math.copysign(max(8,min(80,abs(ep)/.0001875*.5)),ep))
            if not(e.w(0x80382C30) and zin>8): x=0; yy=-min(80,max(0,(zin-1)*10)) if RD else 0
            sl=lambda c,t:c+max(-26,min(26,t-c)) if abs(t)>abs(c) else t
            if zin>1: x=int(sl(zx,x)); yy=int(sl(zy,yy))
            zx,zy=x,yy
            if T>=Tp-1 and not tk: b='Z A'; tk=1; x=yy=0; sT=e.n
        e.step(b,x,yy); L.append((e.w(0x80040CF4)-fl,s['p'],s['t'],cam(e),e.w(0x800AC0E0)))
        if tk and e.n>sT+8: break
        if shot and tk and e.n==sT+2: e.shot(shot)
    ph=e.rd(0x800B0598,0x3a0*3); return L,ph,r_e,list(e.log)
dep=66
RD=1
if __name__=='__main__':
    tag=sys.argv[1]; ST=sys.argv[4]; OY=float(sys.argv[3]); e=Biz(tag,secs=58); t=time.time(); e.step(); out=[]
    for i,(Tb,by,Tp,OX,OY) in enumerate(eval(sys.argv[2])):
        if time.time()-t>50: break
        L,ph,er,lg=go(e,Tb,by,Tp,OX,OY,'/srv/bz/w/s3%s%d.png'%(tag,i),st=ST); out.append((Tb,by,Tp,L,lg,ph))
        yy=[]; 
        for l in L:
            if not yy or yy[-1][0]!=l[0]: yy.append((l[0],round(l[1][1]-bsim.YH-151.8)))
        print(Tb,by,Tp,[q for q in yy if q[1]<0 and q[0]>140],er,flush=True)
    pickle.dump(out,open('/tmp/sy/s3%s.p'%tag,'wb')); e.close()
