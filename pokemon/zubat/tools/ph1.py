from lib import *
import math,pickle
def cam(e):
    c=e.w(0x80382C30); return [e.rf(c+0x3c+4*i) for i in range(6)]
def ang(c): 
    d=[c[3+i]-c[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
class Aim:
    """slew limited zoom aim"""
    def __init__(s,mx=60,sl=6): s.x=s.y=0; s.mx=mx; s.sl=sl
    def __call__(s,c,tgt,vel,lead=3):
        y,p=ang(c); t=[tgt[i]+vel[i]*lead-c[i] for i in range(3)]; ey=wrap(math.atan2(t[0],t[2])-y); ep=math.atan2(t[1],math.hypot(t[0],t[2]))-p
        def f(cur,err,g):
            w=err/g/6; w=max(-s.mx,min(s.mx,w)); return cur+max(-s.sl,min(s.sl,w-cur))
        s.x=f(s.x,-ey,.0003125); s.y=f(s.y,ep,.0001875); r=lambda v:0 if abs(v)<1 else int(v+math.copysign(7 if abs(v)<8 else 0,v))
        return r(s.x),r(s.y),ey,ep
if __name__=='__main__':
    e=Biz('ph1',secs=300); menu(e,4); A=Aim(); fl=0; order=[1,2]; k=0; last=-99; prev={}
    while e.n<1000:
        T=e.w(0x80040CF4)
        if e.n<510: e.step(); continue
        if e.n==510: e.save('/srv/bz/w/start.State')
        P={z['beh']:z for z in pokes(e)}; c=cam(e); q=P.get(order[k]); 
        if not q: break
        pv=prev.get(order[k]); v=[0,0,0]
        if pv and pv[0]!=T: v=[(q[a]-b)/(T-pv[0]) for a,b in zip('xyz',pv[1])]
        prev={b:(T,[z[a] for a in 'xyz'],) for b,z in P.items()} 
        x,y,ey,ep=A(c,(q['x'],q['y'],q['z']),v)
        b='Z'; h=math.hypot(ey,ep)
        if h<.012 and e.n-last>30: last=e.n; print('shot',e.n,T,order[k],h)
        if e.n-last<2: b='Z A'
        e.step(b,x,y); f2=e.w(0x8033E138)
        if e.n%10==0 or f2!=fl: print(e.n,T,'ang',[round(a,2) for a in ang(c)],'err',round(ey,3),round(ep,3),'st',x,y,hex(f2),flush=True)
        if e.n%50==0: e.shot('/srv/bz/w/p%d.png'%e.n)
        if f2!=fl:
            fl=f2; k+=1; 
            if k>1: break
            last=e.n
    e.save('/srv/bz/w/two.State'); pickle.dump(e.log,open('two.log','wb')); print('end',e.n); e.close()
