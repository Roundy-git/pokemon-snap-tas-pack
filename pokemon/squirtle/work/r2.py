# r2.py from plan.p nacts tag [tail] : ride the first nacts acts of a plan from a saved state, sync, save
from gq import *
import glob
f,pl,k,o=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; q=pickle.load(open(pl,'rb')); A=q[1][:k]
g=G('r'+o,110); g.load(f)
while g.z is None: g.step()
REC=hook(g); w=world(co.start(SW)); B_=open('st/%s.wb'%f,'rb').read(); C.memmove(C.byref(w),B_,len(B_)); 
print('t',w.c.t,g.z.t)
while w.c.t<g.z.t: wstep(w,0,0,0)
sync(w,g); w.nrand=0
L=[tuple(u) for u in lst(w,A,int(sys.argv[5]) if len(sys.argv)>5 else 2)[0]]
ZE,i,note=feed(g,w,L,o,100); print(i,len(L),note[-6:]); w=ZE[i]; print(show(w)); print(dv(g,w)); w.nrand=0; g.save(o)  # no sync here: memory can be read half a step early, which moves items wrongly
open('st/%s.wb'%o,'wb').write(bytes(w))
pickle.dump((REC,[bytes(ZE[0])]*len(ZE[:i+1]),L),open(o+'.rec','wb')); g.e.close()
