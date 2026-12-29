from look import *
import sys
e=Biz('m0',secs=112); t=time.time(); e.step(); e.load('/srv/bz/w/k3a.State'); e.step(); W=lambda a,v: e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v))
sv=0
while time.time()-t<95:
    c=cart(e)
    if c[2]==0x800f5a78 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5a94 and c[0]<.95: W(0x80366BA4,.955)
    if c[2]==0x800f5ab0 and c[0]<.36: W(0x80366BA4,.36)
    if c[2]==0x800f5ab0 and c[0]>.4:
        if not sv: e.save('/srv/bz/w/B36.State'); sv=e.n
        s=scy(e); x,y,ey,ep,L=stick(e,[s['p'][0],s['p'][1]+150,s['p'][2]]) ; e.step('',x,y)
        if (e.n-sv)%50==0: e.shot('/srv/bz/w/l%d.png'%((e.n-sv)//50)); print((e.n-sv)//50,cart(e)[:2],[round(v) for v in s['p']],round(L),[round(v) for v in ang(e)[2]],flush=True)
        if c[0]>.97: break
    else: e.step()
e.close()
