from jp import *
z0=pickle_load('b6')[1]
def sim(nR,cT=850,zT=1200,cut=(4980-z0.t)):
    q=cpy(z0)
    for i in range(cut): co.step(q,(1 if i==cT else 0)|(0x10 if i<nR else 0)|(0x2000 if i>=zT else 0),0,0)
    return q
Y=lambda q:(math.atan2(q.at[0]-q.eye[0],q.at[2]-q.eye[2]),math.atan2(q.at[1]-q.eye[1],math.hypot(q.at[0]-q.eye[0],q.at[2]-q.eye[2])))
import math
lo=min(range(780,960,1),key=lambda n:abs(sim(n).m-.4005) if sim(n).blk==4 else 9); q=sim(lo); print('nR',lo,q.blk,q.m,q.t,Y(q)); print('at (4754-z0.t)',sim(lo,cut=(4754-z0.t)).m,sim(lo,cut=(4754-z0.t)).blk)
for c in (2,1): 
    q=cpy(z0)
    print(c)
if 1:
    g=JG('t11',100); g.load('b6'); a=g.z.t
    while g.z.t-a<(4754-z0.t) : i=g.z.t-a; g.step(('C_Right ' if i==850 else '')+('R' if i<lo else ''))
    print('T',g.T(),g.z.t,g.z.blk,g.z.m,'err',g.err,g.lag[-8:],Y(g.z)); g.save('r4'); g.e.close()
