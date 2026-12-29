import sys; sys.path.insert(0,'/mnt/project-files/bizhawk'); sys.path.insert(0,'/tmp/w')
from biz import *
import pickle
tag=sys.argv[1]; dash=int(sys.argv[2]); e=Biz('ride'+tag); e.step(); e.load('/srv/bz/w/riv.st')
e.log=pickle.load(open('/tmp/w/r0.log','rb')); T=[]; done=set(); D='/srv/bz/w/'
def abspos():
    b=e.w(0x80366BAC); idx=e.w(b); d=e.w(b+4); wp=[e.rf(d+4+4*i)*100 for i in range(3)]; c=e.w(0x80382C30)
    E=[e.rf(c+0x3c+4*i) for i in range(6)]; return idx,wp,E
import time; t=time.time()
for i in range(9000):
    e.step('R' if dash else ''); idx,wp,E=abspos(); m=e.rf(0x80366BA4)
    T.append((e.n,idx,m,e.rf(0x80366BA8),[a+b for a,b in zip(E[:3],wp)],[a+b for a,b in zip(E[3:],wp)]))
    if i%300==0: print(i,idx,round(m,3),[round(x) for x in T[-1][4]],round(time.time()-t),flush=True)
    k=idx+int(m*10)/10
    if k>=2.5 and k<=5.2 and k not in done: done.add(k); e.save(D+'riv%s_%.1f.st'%(tag,k)); pickle.dump(e.log,open('/tmp/w/riv%s_%.1f.log'%(tag,k),'wb'))
    if idx>=5 and m>.3: break
pickle.dump(T,open('/tmp/w/ride%s.p'%tag,'wb')); e.close()
