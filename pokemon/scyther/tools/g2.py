from look import *
import pickle,time,sys
tag,st,btn=sys.argv[1],sys.argv[2],sys.argv[3].replace('-',''); e=Biz('g'+tag,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/%s.State'%st); e.step()
pm=-1;s0=None;n=0;q=[.505,.515,.56,.6,.64,.66,.68]; lm=0
while time.time()-t<52:
    e.step(btn); n+=1
    if n%4: continue
    m,l,b=cart(e); ls=e.w(0x80040CF4)
    while q and m>q[0]: print(tag,q[0],ls,'p',round(scy(e,0)['path'],3),'eye',[round(v) for v in cam(e)[:3]],flush=True); q.pop(0)
    if not q: break
    if m>.51 and not lm: lm=1; e.save('/srv/bz/w/G%s.State'%tag)
print(tag,'end',n,ls,m); e.save('/srv/bz/w/E%s.State'%tag); e.close()
