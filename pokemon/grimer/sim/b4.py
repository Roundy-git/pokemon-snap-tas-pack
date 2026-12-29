# phase 1: stall and steer with a rolling horizon until p reaches Pe
from p6 import *
src,tag,W,H,Th,lim,Pe,fresh=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8]); t=time.time()
c=C3(tag,GO); c.pair=True; c.load(pickle.load(open(src+'.p','rb'))); c.pend=0; c.sn=0
if fresh:
    for i in range(4):
        if c.e.w(0x80382BFC)==0: break
        for j in range(17): c.step('C_Left' if j<2 else '',raw=True)
p=P5(c,W=W,H=H,skill=.8,nmax=1,lamn=2.,lamr=.02); n=0
while time.time()-t<lim and c.p()<Pe:
    T1=c.T()+Th; p.Tend={1:T1,2:T1,3:T1}; p.turn(p.plan()[0][0]); n+=1
    if n%20==0: print(info(c),'F %.0f %.0f %.0f(pos %.0f)'%(F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2]),F3(*c.pose(3)),F3p(*c.pose(3)[:2])),{k:round(v) for k,v in p.best.items()},'%.0fs'%(time.time()-t),flush=True)
    if n%20==0: pickle.dump(c.save('m%d'%(n//20)),open('%s_m%d.p'%(tag,n//20),'wb'))
pickle.dump(c.save('end'),open(tag+'.p','wb')); print('end',info(c)); c.e.close()
