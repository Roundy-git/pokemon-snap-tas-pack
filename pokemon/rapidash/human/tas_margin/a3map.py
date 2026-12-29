# apple 3: where the middle and right Rapidash stop for each aim and throw frame (no last apple)
from ph import *; from shm import plan
tag=sys.argv[1]; KS=eval(sys.argv[2]); DY=eval(sys.argv[3]); DP=eval(sys.argv[4]); d=D('a3'+tag,'S0',secs=112); d.ev=[]; P=plan(); T=time.time(); R=[]
for b,x,y in P[:216]: d.step(b,x,y)
d.save('A3'+tag)
while d.k<230: d.step(*P[d.k])
A0=tuple(d.aim); print('TAS aim %.3f %.3f'%A0)
for k3 in KS:
    for dp in DP:
        for dy in DY:
            if time.time()-T>66: break
            d.load('A3'+tag); d.sx=d.sy=0; d.ev=[]
            while d.k<k3: d.steer(A0[0]+dy,A0[1]+dp,'',mx=75,gain=300)
            a=tuple(d.aim); d.step('A',0,0); d.step('A',0,0)
            while d.k<304: d.step('R' if d.k<k3+4 else '',0,0)
            g=lambda o:[e[0] for e in d.ev if e[1]&0xfffff==o and e[2]=='3810' and e[0]>235]
            R.append((k3,round(a[0]-A0[0],3),round(a[1]-A0[1],3),g(0x6030),g(0xba30))); print(R[-1],flush=True)
d.e.close(); pickle.dump(R,open('a3_%s.p'%tag,'wb'))
