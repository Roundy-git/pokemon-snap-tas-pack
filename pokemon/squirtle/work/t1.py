from gq import *
Q=pickle.load(open('P1_1.p','rb')); A=Q[0][1]; g=G('t1',160); g.load('start')
for _ in range(8):
    g.step()
    if g.z is not None: break
REC=hook(g); w=world(co.start(SW)); 
while w.c.t<g.z.t: wstep(w,0,0,0)
print('z',g.z.t,w.c.t,g.z.m,w.c.m,w.step)
L=[(0,0,0)]*(300-w.step); z=cpw(w); seq(z,L); L+=[tuple(u) for u in lst(z,A,260)[0]]
ZE,i,note=feed(g,w,L,'t1',150); print(i,len(L),note[-6:]); w=ZE[i]; print(show(w)); print(dv(g,w)); g.save('t1'); open('st/t1.wb','wb').write(bytes(w))
pickle.dump((REC,[bytes(z) for z in ZE[:i+1]],L),open('t1.rec','wb')); g.e.close()
