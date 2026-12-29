# real ride 1: ball at G1, apples for S1; record everything per step
from take2 import *
A=pickle.load(open('p1.p','rb'))[0]
g=G('r1',400); g.load('b1'); w=world(g.z)
M=g.mons((27,74)); 
for m,v in zip(M,w.v): print(m['id'],m['x'],m['y'],m['z']-4000,m['yaw'],m['an'],m['at'],[a-b for a,b in zip(m['cx'],m['loc'])],hex(m['ma']))
REC={}; f0=g.step
def step(*a,**k):
    n=f0(*a,**k); REC[g.z.t]=(g.z.t,g.last,[(m['id'],m['an'],m['at'],m['loc'],m['yaw'],m['cx'],m['pd'],m['it'],m['tg'],m['hid'],m['ma']) for m in g.mons((27,74))],[(t['id'],t['st'],t['p']) for t in g.items()]); return n
g.step=step
L,z=lst(w,A,190); ZE,i,note=feed(g,w,L,'r1',150); print(i,len(L),note[-6:]); w=ZE[i]; print(show(w)); print(dev(g,w)); g.save('r1a')
pickle.dump((REC,L,bytes(w)),open('r1.rec','wb'))
for k in sorted(REC)[-230::6]:
    r=REC[k]; print(k,round(r[1],2),[(round(x[2],1),x[1],hex(x[10])[-5:],[round(q) for q in x[3]],round(x[4],2),round(x[5][1]-x[3][1],1)) for x in (r[2][0],r[2][3])],r[3][:1])
