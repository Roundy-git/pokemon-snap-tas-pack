from look import *
import time,pickle,sys
e=Biz('m1',secs=95); t=time.time(); e.step(); e.load('/srv/bz/w/A42.State'); e.step(); L=[]
wr(e,0x80366BA4,.50)
for _ in range(4): e.step()
s=scy(e,0); ls0=e.w(0x80040CF4); thr=None; fl=None; lastan=None; poked=0
while time.time()-t<80:
    m=cart(e)[0]; ls=e.w(0x80040CF4); s=scy(e,0); b=''
    if not poked:  # want p=.0 at throw (m .552): ~82 steps later at .00465/step
        ud=e.w(s['o']+0x58); wr(e,ud+0xEC,(.91-.00465*82*(.552-m)/.052)%1); poked=1
    tgt=[-60,300,-100]; x,y,ey,ep,nf=aimstick(e,tgt)
    if fl: x,y,_,_,_=stick(e,[s['p'][0],s['p'][1]+90,s['p'][2]]) if s and s['p'] else (0,0,0,0,0)
    if thr is None and m>.552: b='B'; thr=ls; print('throw',ls,m,ey,ep,nf,quick(s))
    e.step(b,x,y); s=scy(e,0); it=items(e); ls=e.w(0x80040CF4)
    if s is None and fl: print('gone',ls); break
    if thr and not fl:
        if s['rad']>1: fl=ls; print('FLUSH',ls,cart(e)[0],quick(s),it[:1]); e.save('/srv/bz/w/fl.State')
        elif ls-thr in (10,20,26,30,40): print(ls-thr,quick(s),it[:1])
        if ls-thr>70: print('miss'); break
    if fl:
        L.append((ls-fl,cart(e)[0],cam(e),s['p'],s['yaw'],s['t'],s['an'],coll(e,s)))
        if s['an']!=lastan or (ls-fl)%40==0: lastan=s['an']; print(ls-fl,round(cart(e)[0],4),quick(s),coll(e,s))
        if ls-fl in(60,140,168,200,260): e.shot('/srv/bz/w/f%d.png'%(ls-fl))
pickle.dump(L,open('/tmp/sy/r7.p','wb')); e.close()
