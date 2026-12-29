from look import *
import time,pickle
e=Biz('m1',secs=95); t=time.time(); e.step(); e.load('/srv/bz/w/A42.State'); e.step(); thrown=0; L=[]; n=0; ph=None
while time.time()-t<80:
    n+=1; s=scy(e,0); D=[-20,330,-150]; x,y,ey,ep,Ls=stick(e,D,60); b=''
    if not thrown and cart(e)[0]>.53 and .93<s['path']<.99: b='B'
    ls=e.w(0x80040CF4); e.step(b,x,y); it=items(e)
    if b: thrown=n; print('throw',ls,cart(e)[0],ang(e),s['p'],s['path'],flush=True)
    s=scy(e,0)
    if thrown and n-thrown<420:
        L.append((e.w(0x80040CF4),cart(e)[0],cam(e),s and (s['p'],s['yaw'],s['t'],s['an'],coll(e,s)),it))
        if n-thrown<60 or (n-thrown)%8==0: print(n-thrown,L[-1][0],round(L[-1][1],4),s and ([round(v,1) for v in s['p']],round(s['yaw'],3),round(s['t'],2),hex(s['an']),coll(e,s)),it[:2],flush=True)
    if thrown and n-thrown==420: break
    if n==1: print(items(e))
pickle.dump(L,open('/tmp/sy/r6.p','wb')); e.close()
