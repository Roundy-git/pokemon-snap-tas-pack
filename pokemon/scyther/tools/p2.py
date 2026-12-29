from look import *
import pickle,time,sys
st,btn,tag=sys.argv[1:4]; e=Biz('q'+tag,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/%s.State'%st); e.step(); L=[]; fr=0; pm=0; stp=None
R0=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
while time.time()-t<52:
    m,l,b=cart(e); s=scy(e,0); ls=e.w(0x80040CF4); L.append((fr,ls,m,b,s and s['path'],cam(e),e.log[-1]))
    if b==0x800f5a94:
        if m==pm and m>0 and not stp: stp=ls; c=cam(e); print('stop',ls,round(m,4),s and round(s['path']%1,3),[(o['id'],round(math.dist(o['p'],c[:3]))) for o in objs(e) if o['p'] and math.dist(o['p'],c[:3])<500],flush=True); e.shot('/srv/bz/w/stop%s.png'%tag)
        if m!=pm and stp: print('go',ls,round(m,4),s and round(s['path']%1,3),flush=True); stp=None
        for q in (.5,.552,.566,.667):
            if pm<q<=m: print('m',q,ls,s and round(s['path']%1,3),flush=True)
        if m>.68: break
        pm=m
    e.step(btn if fr<R0 else '',0,0); fr+=1
print('end',fr,ls,m,time.time()-t); pickle.dump(L,open('p2%s.p'%tag,'wb')); e.close()
