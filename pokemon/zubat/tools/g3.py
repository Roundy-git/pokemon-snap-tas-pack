import sys; from w2 import *
f=sys.argv[1]; rs=pickle.load(open(f,'rb')); r0=[x for x in rs if x[2][2]/2%8==2][0]; zb.L.setlim(0,len(zb.RAIL)-1); A=r0[2]; E0=struct.unpack('>3f',r0[3][8:20]); t0=time.time(); o=[]
import itertools
def go(dz,hl,lw,it):
    r=r0[3][:8]+struct.pack('>3f',E0[0],E0[1],E0[2]+dz)+r0[3][20:]; a=({'HL':(A[0]['HL'][0],0,hl),'HR':(A[0]['HR'][0],0,0),'LOW':(A[0]['LOW'][0],0,lw)},'',A[2]); return bestaim(r,a,it)[0]
C=list(itertools.product((-4,0,4,8),(69.3,79.2,89.1,99,108.9,118.8),(39.6,49.5,59.4)))
for c in C:
    if time.time()-t0<25: o.append((go(*c,1200),c))
o.sort(reverse=True); p=[]
for _,c in o[:12]:
    if time.time()-t0<50: p.append((go(*c,8000),c))
p.sort(reverse=True); print(f,'grid',len(o)); [print(x,flush=True) for x in p[:5]]
