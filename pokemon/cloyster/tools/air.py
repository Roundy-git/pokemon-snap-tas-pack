from T import *
import json
w=int(sys.argv[1]); btn=['','A','B'][w]; g=G('w%d'%w,112); N='C3_106_161_116'; g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); px=py=0; i=0; L=[]
nx=60
while i<330:
    E,y,p=aim(g.e); m=mon(g,2)
    if m is None: print(btn,'#2 gone at k2',g.T-g.ev[2][0]); break
    d=(m['x']-E[0],m['y']+133-E[1],m['z']-E[2]); h=math.hypot(d[0],d[2])
    ty=math.atan2(d[0],d[2]); tp=math.atan2(d[1],h)+.13*h/650
    if btn and i>=30 and i%50==0 and i<230: g.step(btn)
    else: px,py=drive(px,py,wr(ty-y),min(.77,tp)-p,cap=80); g.step('',px,py)
    i+=1; T=g.T
    L.append((T-g.ev[2][0],m['x'],m['y'],m['z'],wr(m['yaw']-(T-g.ev[2][0])*math.pi/60),m['fl'],m['at']))
pickle.dump(L,open('air%d.p'%w,'wb')); g.e.close()
