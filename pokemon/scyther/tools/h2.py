import sys; _a=sys.argv; sys.argv=['x','q','65','[]']
from s7 import *; from s2 import aimE; tag=_a[1]; V=eval(_a[2])
fl=bsim.FL0; HV=bsim.YH+151.8
e=Biz('H'+tag,secs=58); t=time.time(); e.step(); out=[]
for Tb,ox,oy,dt in V:   # ox,oy: crosshair offset (rad) from Scyther (pos+95) at throw; dt logic steps throw->A
    if time.time()-t>44: break
    e.load('/srv/bz/w/Fd.State'); e.log=[]; e.c={}; sc=SC(); thr=0; tk=0; L=[]; dd=[]
    while 1:
        T=e.w(0x80040CF4)-fl; b='Z' if thr else ''; x=yy=0
        if not thr:
            ay,ap,Ev=ang(e); s=scy(e,0); hy=HV if T>30 else s['p'][1]; c=[bsim.X0-Ev[0],HV+95-Ev[1],bsim.Z0-Ev[2]]; Lc=math.sqrt(sum(v*v for v in c)); y,p,E=aimdir(e)
            x,yy,ey,ep=sc(e,y+wrap(math.atan2(c[0],c[2])+ox-ay),p+math.asin(c[1]/Lc)+oy-ap,T>Tb-25)
            if T>=Tb-1: thr=T; b='B'; x=yy=0; info=('ay %.3f y %.3f E %s hit'%(ay,y,[round(q,1) for q in E]),round(ey,3),round(ep,3),'cam %.3f ball %.3f'%(ap,p))
        elif T>=thr+dt and not tk: b='Z A'; tk=e.n
        e.step(b,x,yy); L.append((e.w(0x80040CF4)-fl,scy(e,0)['p'][1]-HV))
        if tk and e.n>tk+8: break
        if tk and e.n==tk+2: e.shot('/srv/bz/w/H%s.png'%tag)
    d=[]; 
    for a in L:
        if a[1]<-1 and (not d or d[-1][0]!=a[0]): d.append((a[0],round(a[1])))
    print((Tb,ox,oy,dt),info,'thr',thr,[q for q in d if q[0]>Tb],flush=True); out.append(((Tb,ox,oy,dt),L,0,0,list(e.log),e.rd(0x800B0598,0x3a0*3)))
pickle.dump(out,open('/tmp/sy/s3%s.p'%tag,'wb')); e.close()
