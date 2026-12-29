from base import *
import time,sys
e=Biz('a',secs=170); t=time.time()
for q in START: e.step(*q)
# nothing until block 3 then save
while True:
    e.step(); 
    if e.n%200==0 or e.n>2810:
        c=cart(e)
        if c[2]==0x800f5a78 and c[0]>.3: e.save('/srv/bz/w/k3a.State'); print('saved',e.n,c,e.w(0x80040CF4)); break
import pickle; pickle.dump(e.log,open('/tmp/sy/k3a.log','wb'))
last=None
while e.n<5600 and time.time()-t<150:
    e.step(); 
    if e.n%30==0:
        S=[(x['p'] and [round(v) for v in x['p']],round(x['yaw'],2),round(x['path'],3),round(x['t'])) for x in objs(e) if x['id']==123]; c=cart(e); M=cam(e)
        print(e.n,e.w(0x80040CF4),hex(c[2])[-2:],round(c[0],3),[round(v) for v in M[:3]],S,flush=True)
    if e.n in(3400,3700,3900): e.shot('/srv/bz/w/b%d.png'%e.n)
e.close()
