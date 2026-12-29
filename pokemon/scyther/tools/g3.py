from look import *
import time,sys
tag=sys.argv[1]; e=Biz('g'+tag,secs=58); t=time.time(); e.step()
for spec in sys.argv[2:]:
    a,h,B=spec.split(':'); a=int(a);h=int(h)
    e.load('/srv/bz/w/Gn.State'); e.step(); n=0; q=[.54,.56,.6,.64,.66]; r=[]; sh=0
    while time.time()-t<54:
        e.step(B if a<=n<a+h else ''); n+=1
        if n%3: continue
        m=cart(e)[0]
        if n==a+60: e.shot('/srv/bz/w/%s_%d.png'%(tag,a))
        while q and m>q[0]: y,p,E=ang(e); r.append((q[0],n,round(scy(e,0)['path'],3),round(math.degrees(y)))); q.pop(0)
        if not q: break
    print(spec,r,flush=True)
e.close()
