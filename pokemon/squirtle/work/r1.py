from gq import *
import glob
Q=[q for f in glob.glob('P2_*.p') for q in pickle.load(open(f,'rb'))]; Q.sort(key=lambda q:-q[0]); k=int(sys.argv[1]); o=sys.argv[2]; A=Q[k][1]; print(Q[k])
g=G('r'+o,170); g.load('start')
while g.z is None: g.step()
REC=hook(g); w=world(co.start(SW))
while w.c.t<g.z.t: wstep(w,0,0,0)
L=[(0,0,0)]*(300-w.step); z=cpw(w); seq(z,L); L+=[tuple(u) for u in lst(z,A,2)[0]]
ZE,i,note=feed(g,w,L,o,150); print(i,len(L),note[-6:]); w=ZE[i]; print(show(w)); print(dv(g,w)); sync(w,g); print(show(w)); w.nrand=0; g.save(o); open('st/%s.wb'%o,'wb').write(bytes(w))
pickle.dump((REC,[bytes(ZE[0])]*len(ZE[:i+1]),L),open(o+'.rec','wb')); g.e.close()
