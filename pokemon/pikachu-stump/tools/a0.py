from lib import *
m=movie('/mnt/project-files/pokemon/scyther/Scyther4460_low_input.bk2')[:5044]; e=Biz('a0',secs=290); t0=time.time(); e.step(); e.load; i=0
last=None
for i in range(1,7000):
    q=m[i] if i<len(m) else ('',0,0)
    e.step(*q)
    if i in (4700,4831,5043): e.save('/srv/bz/w/a%d.State'%i); print('SAVE',i,T(e),cart(e),[d(x) for x in pk(e)],flush=True)
    if i>4700 and i%10==0:
        print(i,T(e),cart(e),[round(v) for v in ang(e)[2]],[d(x) for x in pk(e)],flush=True)
    if i>4800 and i%100==0: e.shot('/srv/bz/w/a0_%d.png'%i)
    if time.time()-t0>270: break
pickle.dump(e.log,open('a0.log','wb')); e.close()
