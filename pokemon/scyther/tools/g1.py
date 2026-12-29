from look import *
import pickle,time,sys
tag,idx,dt,kind,btn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5].replace('-',''); e=Biz('g'+tag,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/HR0.State'); e.step()
l0=e.w(0x80040CF4); thr=0; go=0; pr={}; pm=0
while time.time()-t<50:
    T=e.w(0x80040CF4)-l0; m=cart(e)[0]; E=cam(e)[:3]
    ob=[o for o in objs(e) if o['id']==idx and o['p'] and math.dist(o['p'],E)<400]
    if T==0 or (thr and T%40==0 and T not in pr) : pr[T]=1; print(tag,T,round(m,4),[(o['id'],[round(v) for v in o['p']],round(math.dist(o['p'],E)),round(o['yaw'],2)) for o in objs(e) if o['p'] and o['id'] in(16,52) and math.dist(o['p'],E)<400],flush=True)
    b=btn; x=y=0
    if ob and kind!='n' and not thr:
        o=min(ob,key=lambda o:math.dist(o['p'],E)); x,y,ey,ep,nf=aimstick(e,[o['p'][0],o['p'][1]+25,o['p'][2]])
        if T>=dt and abs(ey)<.03 and abs(ep)<.03: b+=' B' if kind=='b' else ' A'; thr=T; e.shot('/srv/bz/w/g%s.png'%tag); print(tag,'throw',T)
    if thr and T==thr+30: e.shot('/srv/bz/w/g%sb.png'%tag)
    e.step(b,x,y)
    if m>.5115 and not go: go=T; print(tag,'GO',T,m,scy(e,0)['path']%1,flush=True)
    if go and m>.66: print(tag,'.66 at',T); break
e.close()
