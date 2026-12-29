from look import *
import time,sys,pickle
class Sm:  # slew limited stick
    def __init__(s,sl=8,lim=55): s.x=s.y=0; s.sl=sl; s.lim=lim
    def __call__(s,x,y):
        f=lambda c,t: c+max(-s.sl,min(s.sl,max(-s.lim,min(s.lim,t))-c))
        s.x=f(s.x,x); s.y=f(s.y,y); return int(s.x),int(s.y)
if __name__=='__main__':
    tag=sys.argv[1]; C=int(sys.argv[2]); PT=float(sys.argv[3]); TG=eval(sys.argv[4]); e=Biz('s'+tag,secs=58); t=time.time(); e.step(); e.load('/srv/bz/w/Gn.State'); e.log=[]; sm=Sm()
    thr=fl=None; L=[]; n=0
    while time.time()-t<52:
        s=scy(e,0); ls=e.w(0x80040CF4); b='C_Left' if C<=n<C+4 else ''; x=y=0
        if n>C+20 and not thr:
            x,y,ey,ep,_=aimstick(e,TG); x,y=sm(x if abs(ey)>.02 else 0,y if abs(ep)>.02 else 0)
            if s['path']%1>=PT and s['path']%1<.99: b='B'; thr=ls; print(tag,'throw n',n,'p %.3f m %.4f err %.3f %.3f'%(s['path']%1,cart(e)[0],ey,ep),flush=True)
        if fl is not None:
            T=ls-fl; q=s['p']; L.append((T,cart(e)[0],cam(e),q,s['yaw'],s['t'])); x,y,_,_,_=stick(e,[q[0],q[1]+80,q[2]],50); x,y=sm(x,y)
            if T>=190: break
        e.step(b,x,y); n+=1
        if thr and fl is None and e.w(0x80040CF4)-thr>8:
            s=scy(e,0)
            if s['rad']>1: fl=e.w(0x80040CF4); e.save('/srv/bz/w/F%s.State'%tag); pickle.dump(list(e.log),open('/srv/bz/w/F%s.log'%tag,'wb')); print(tag,'FLUSH',fl,'after',fl-thr,quick(s),'p %.3f'%(s['path']%1),'m %.4f'%cart(e)[0],flush=True)
            elif e.w(0x80040CF4)-thr>60: print(tag,'miss'); break
    if L:
        for T in (0,60,129,157,167): l=min(L,key=lambda l:abs(l[0]-T)); print(tag,l[0],'m %.4f'%l[1],[round(v) for v in l[2][:3]],quick(scy(e,0))[1:2])
    pickle.dump((fl,L),open('/tmp/sy/s1%s.p'%tag,'wb')); e.close()
