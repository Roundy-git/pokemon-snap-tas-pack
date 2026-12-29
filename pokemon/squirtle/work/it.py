import sys
from gq import *
REC,ZE,L=pickle.load(open(sys.argv[1]+'.rec','rb')); w=W3(); C.memmove(C.byref(w),ZE[0],len(ZE[0])); a,b=int(sys.argv[2]),int(sys.argv[3])
for u in L:
    wstep(w,*u); t=w.c.t
    if a<=t<b: print(t,'E',list(w.ev)[:4],[(w.id[i],x.state,round(x.pos[0],1),round(x.pos[1],1),round(x.pos[2],1),round(x.rest,1),hex(x.hit)) for i,x in enumerate(w.it) if x.state>0],[(v.cmd,v.csrc) for v in w.v])
