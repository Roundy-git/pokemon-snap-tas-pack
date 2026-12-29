# ride to Meowth holding R with real inputs; args: invisible(0/1) out
import sys,time,pickle; sys.path[:0]=['/srv/bz','/tmp/w/emu']
from bzemu import *; from c2 import snap
import tr
inv=sys.argv[1]; out=sys.argv[2]; ev={}; SV=set()
for k,l in enumerate(tr.L[:215]): ev[k]=tr.parse(l)
b=Bz(100,every=True); t=None; sv=0; last=None
try:
    while True:
        f=b.wait()
        if t is None: t=time.time(); b.cmd('I '+inv)
        if len(sys.argv)>3 and f==100: b.cmd(f'W {0x40F40} {int(sys.argv[3],16)}')
        if f<215: q=ev[f]; b.go(q[0],q[1],q[2]); continue
        if b.step!=last:
            last=b.step; b.f=f; 
            if f%50==0 or f>1100:
                c=b.w(0x80382C30)
                if c>>24==0x80:
                    S=snap(b); m=[(round(p['P'][0]),round(p['P'][1]),round(p['P'][2])) for p in S['p'] if p['id']==52 and p['P']]
                    if f%50<2: print(f,b.step,[round(v) for v in S['eye']],m,'%.0fs'%(time.time()-t),flush=True)
                    if any(abs(a[1]-323)<2 and a[0]!=0 for a in m): print('M2 at',f,b.step,S['eye'],m); break
                    if f>1080 and f//40 not in SV and not SV.add(f//40): b.save(f'/srv/bz/w/{out}_{f}.State')
        b.go(0x1000 if f>260 else 0)
except EOFError: print('eof',f)
pickle.dump(b.log,open(f'/tmp/bk/{out}.p','wb')); b.close(); print(time.time()-t)
