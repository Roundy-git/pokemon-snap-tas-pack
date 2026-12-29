# for every sudden jump of the cart in block 1: can a ball thrown right after it hit Geodude 3 on the wall?
from ss import *
import numpy as np
lat=float(sys.argv[1]); w=ldw=None
q=pickle.load(open('st/k1.p','rb')); z=St(); C.memmove(C.byref(z),q[1],C.sizeof(z))
# view choices: turn count
def mk(turn):
    y=cpy(z)
    for _ in range(40): co.step(y,0,0,0)
    for b in turn:
        co.step(y,b,0,0)
        for _ in range(20): co.step(y,0,0,0)
    return y
V={n:mk(t) for n,t in dict(f=(),r=(1,),l=(2,),b=(4,)).items()}
G3=(3002,342.5,720); G2=(1845,390,1374)
for n,y in V.items(): print(n,'yaw %.2f'%y.yaw,'dir',y.dir,'di',y.di,y.cp,y.thr, [round(a-b,1) for a,b in zip(y.at,y.eye)])
SPT=[float(x) for x in sys.argv[2].split(',')]
for m0 in SPT:
    hits=[]
    y=V['r']; prev=None; ms=np.arange(m0-.0012,m0+.0006,2.5e-8 if 0 else 6e-8,dtype=np.float32); ms=np.unique(ms)
    P=np.zeros((len(ms),3)); 
    for i,m in enumerate(ms):
        a=cpy(y); a.m=float(m); a.cp=lat; co.step(a,0,0,0); P[i]=a.pos[:]
    med=np.array([np.interp(np.arange(len(ms)),np.arange(0,len(ms),200),P[::200,k]) for k in range(3)]).T; dJ=P-med; J=np.abs(dJ).max(1); b=np.where(J>15)[0]
    print(m0,'n',len(b),'jump',dJ[b[len(b)//2]].round() if len(b) else None,'pos',med[b[len(b)//2]].round() if len(b) else None,'m',[(ms[c],) for c in b[:3]],flush=True)
    if not len(b): continue
    m=float(ms[b[len(b)//2]]); 
    for n,y in V.items():
        a=cpy(y); a.m=m; a.cp=lat; a.thr=1
        # previous normal step so that velocity is right
        p=cpy(y); p.cp=lat; p.m=m-.00034; co.step(p,0,0,0); a.pos[:]=p.pos[:]; a.pp[:]=p.pp[:]; a.thr=0
        co.step(a,0,0,0); r0=reach(a,G3,90); v0=[round(x) for x in a.vel]; co.step(a,0,0,0); r1=reach(a,G3,90); print('  view',n,'on step',v0,'miss %.0f'%r0[0],r0[1],'after',[round(x) for x in a.vel],'miss %.0f'%r1[0],r1[1],flush=True)
print('--- exact hits')
def hs(c,mon,kind=0xA2):
    w=world(c); o=(C.c_int*3000)(); n=VL.hitscan(co.c,C.byref(w),kind,mon,o,1000); return n,[tuple(o[3*i:3*i+3]) for i in range(min(n,1000))]
for m0 in SPT:
  for dash in (0,1):
    y=cpy(V['r']); 
    p=cpy(y); p.cp=lat; p.m=m0-.02
    for _ in range(12): co.step(p,0x10*dash,0,0)
    ms=np.arange(m0-.0008,m0+.0006,6e-8,dtype=np.float32); ms=np.unique(ms); best=0
    q0=None
    for i,m in enumerate(ms):
        a=cpy(p); a.m=float(m)-0; co.step(a,0x10*dash,0,0); 
        if q0 is not None and abs(a.pos[0]-q0)>15:
            b=cpy(a); co.step(b,0x10*dash,0,0); n,h=hs(b,2)
            if n>best: best=n; print(m0,'dash',dash,'m',m,'vel',[round(x) for x in b.vel],'hits',n,h[:3])
        else: q0=a.pos[0]
