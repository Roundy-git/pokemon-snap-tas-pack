from bz1 import *
from ai import D
import numpy as np
tag,T,seeds=sys.argv[1],int(sys.argv[2]),[int(a) for a in sys.argv[3:]]
g=G(tag); e=g.e; out={}
for sd in seeds:
    e.load('/srv/bz/w/evB_a.st'); e.ev('memory.write_u32_be(0x40F40,%d) return 1'%(sd*2654435761%2**32)); P=[]; e.step(); p0=e.rf(0x80366BA4); far=0
    for i in range(T):
        e.step()
        if i%20==0:
            g.wf(0x80366BA4,p0)
        if i%60==1:
            q=[m for m in g.mons() if m[0]==80]
            if not q: P.append((i,None)); break
            p=g.pos(q[0]); P.append((i,*p,e.rf(0x80366BA4)+g.org()[1])); dd=float(D(np.array((p[0],p[2]))))
            if dd>far+4: far=dd; e.save('/srv/bz/w/far_%s_%d.st'%(tag,sd))
    out[sd]=P; print(sd,len(P),P[-1],'far',round(far,1),flush=True); pickle.dump(out,open('b3_%s.p'%tag,'wb'))
e.close()
