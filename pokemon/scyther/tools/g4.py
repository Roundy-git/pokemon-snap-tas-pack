from look import *
import time,sys
tag=sys.argv[1]; C=int(sys.argv[2]); e=Biz('g'+tag,secs=58); t=time.time(); e.step()
e.load('/srv/bz/w/Gn.State'); e.step(); th=[int(x) for x in sys.argv[3:]]
for n in range(min(th)-1): e.step('C_Left' if C<=n<C+4 else '')
n0=min(th)-1; e.save('/srv/bz/w/T%s.State'%tag)
for a in th:
    if time.time()-t>50: break
    e.load('/srv/bz/w/T%s.State'%tag); n=n0; fl=0; lp=None; p0=scy(e,0)['path']; near=9e9
    while n<a+60:
        e.step('B' if n==a else ''); n+=1
        if n==a: y,p,E=aimdir(e); p1=scy(e,0)
        if n>a+8:
            it=items(e); s=scy(e,0)
            if it: lp=it[0][2]; near=min(near,math.dist(lp,s['p']))
            if s['rad']>1: fl=n; break
    s=scy(e,0); print(C,a,'throw p %.3f'%(p1['path']%1),'yaw/el',round(math.degrees(y)),round(math.degrees(p),1),'flush' if fl else 'no',fl-a,'p %.3f'%(s['path']%1),[round(v) for v in s['p']],'yaw %.2f'%s['yaw'],'ball',lp,round(near),'m %.3f'%cart(e)[0],flush=True)
e.close()
