# from T122: throw ball at Tb, zoom, aim, shoot at Tp. args tag Tb by tp ox oy
from look import *; import bsim,time,pickle,sys,numpy as np
def go(e,Tb,by,Tp,ox,oy,shot=None,fl=2948,log=False,tilt=0):
    e.load('/srv/bz/w/T122.State'); e.c={}; L=[]; thr=0;tk=0; n=0; zin=0
    y_,EL,nf=bsim.aim(Tb,[bsim.X0,bsim.YH+148.5+bsim.CO+by,bsim.Z0]); YW=y_
    while True:
        T=e.w(0x80040CF4)-fl; y,p,E=aimdir(e); b='';x=yy=0; s=scy(e,0)
        if not thr:
            ey=wrap(YW-y); ep=EL-p; x=0 if abs(ey)<.0028 else -int(math.copysign(max(17,min(70,abs(ey)*250)),ey)); yy=0 if abs(ep)<.0008 else int(math.copysign(max(7,min(70,abs(ep)*230)),ep))
            if T>=Tb-1: b='B'; thr=1; x=yy=0
        else:
            b='Z'; zin+=1
            if e.w(0x80382C30) and zin>8:
                ay,ap,Ev=ang(e); c=[s['p'][0]-Ev[0],bsim.YH+148.5-dep+95-Ev[1],s['p'][2]-Ev[2]]; Lc=math.sqrt(sum(v*v for v in c))
                wy=math.atan2(c[0],c[2])+ox; wp=math.asin(c[1]/Lc)+oy; ey=wrap(wy-ay); ep=wp-ap
                x=0 if abs(ey)<.003 else -int(math.copysign(max(8,min(80,abs(ey)/.0003125*.5)),ey)); yy=0 if abs(ep)<.002 else int(math.copysign(max(8,min(80,abs(ep)/.0001875*.5)),ep))
            if T>=Tp-1 and not tk: b='Z A'; tk=1; x=yy=0; sT=e.n
        e.step(b,x,yy); L.append((e.w(0x80040CF4)-fl,s['p'],s['t'],cam(e),e.w(0x800AC0E0)))
        if tk and e.n>sT+8: break
        if shot and tk and e.n==sT+2: e.shot(shot)
    ph=e.rd(0x800B0598,0x3a0*3); return L,ph
dep=60
if __name__=='__main__':
    tag=sys.argv[1]; e=Biz(tag,secs=58); t=time.time(); e.step(); out=[]
    for i,(Tb,by,Tp) in enumerate(eval(sys.argv[2])):
        if time.time()-t>50: break
        L,ph=go(e,Tb,by,Tp,0,-.03,'/srv/bz/w/r9%s%d.png'%(tag,i)); out.append((Tb,by,Tp,L,ph))
        yy=[]; 
        for l in L:
            if not yy or yy[-1][0]!=l[0]: yy.append((l[0],round(l[1][1]-449.8)))
        print(Tb,by,Tp,[q for q in yy if q[1]<0],flush=True)
        for j in range(3):
            p=ph[0x3a0*j:0x3a0*(j+1)]; v=struct.unpack('>I5f',p[0x20:0x38]); 
            if v[0]>>19==123: print('  rec',j,p[:4].hex(),(v[0]>>13)&63,[round(q,2) for q in v[1:]],[round(q,1) for q in struct.unpack('>6f',p[8:32])])
    pickle.dump(out,open('/tmp/sy/r9%s.p'%tag,'wb')); e.close()
