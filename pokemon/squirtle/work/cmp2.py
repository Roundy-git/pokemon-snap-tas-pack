import sys
from gq import *
REC,ZE,L=pickle.load(open(sys.argv[1]+'.rec','rb')); w=W3(); C.memmove(C.byref(w),ZE[0],len(ZE[0])); W_={}
for u in L: wstep(w,*u); W_[w.c.t]=cpw(w)
P={}
for t in sorted(REC):
    if t not in W_ or REC[t][1]>.02 or t%2: continue
    z=W_[t]; of=OFFW[z.c.blk]
    for i,m in REC[t][2].items():
        v=z.v[i]; d=math.hypot(m[2][0]-of[0]-v.x,m[2][2]-of[1]-v.z); k=(SN[v.st],m[0],v.an,d>.1)
        if P.get(i)!=k: P[i]=k; print(t,NMN[i],k,'at',m[1],v.at,'yaw',round(m[3],2),round(v.yaw,2),'d',round(d,1), '' if m[0]==v.an else '<<<<')
