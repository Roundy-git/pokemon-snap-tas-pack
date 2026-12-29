from drv import *
import os,sys
# true lowest aim over the course for one yaw: hold the stick down and log
yaw=float(sys.argv[2]); n=sys.argv[1]; AN.pmin.restype=ct.c_double; P=L('lm%d'%os.getpid() if 0 else 'lm'+n+sys.argv[2][1:],'/srv/bz/w/%s.State'%n,60); P.lt=0; [P.step() for _ in range(6)]; P.settle(14); R=[]
px=0
while P.T()<6335:
    E,y,p=aim(P.e); dy=wr(yaw-y); x=max(-72,min(72,-dy*900)); x=max(px-12,min(px+12,x)); px=x; P.step('',int(x) if abs(x)>=16 else (int(math.copysign(20,-dy)) if abs(dy)>.006 else 0),-72)
    if P.done: g=gp(P); R.append((P.T(),g,y,p,AN.pmin(ct.c_double(g),ct.c_double(y))))
P.e.close()
for r in R[::3]: print('T%d p %.4f yaw %.3f pitch %.3f table %.3f'%r)
pickle.dump(R,open('lm_%s%s.pk'%(n,sys.argv[2]),'wb'))
