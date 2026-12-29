from luck import *
import numpy as np
dy=lambda a,b:(a-b+math.pi)%(2*math.pi)-math.pi
class Thr(Run):
    def items(s):
        e=s.e; o=e.w(0x8004A9F8); r={}
        while o>>24==0x80 and len(r)<12:
            ud=e.w(o+0x58)
            if ud>>24==0x80: r[o]=(np.array([e.rf(ud+0x20+4*j) for j in range(3)]),np.array([e.rf(ud+8+4*j) for j in range(3)]),e.rf(ud+4))
            o=e.w(o+4)
        return r
    def view(s): c=cam(s.e); return math.atan2(c[3]-c[0],c[5]-c[2]),math.asin(max(-1,min(1,(c[4]-c[1])/20))),c[:3]
    def move(s,ux,uy,mx=50):
        n=max(math.ceil(abs(ux)/mx),math.ceil(abs(uy)/mx)); ax=ay=0
        for i in range(n):
            x=int(round(ux*(i+1)/n))-ax; y=int(round(uy*(i+1)/n))-ay; ax+=x; ay+=y; s.step('',x if abs(x)>=7 else 0,y if abs(y)>=7 else 0)
        return n
    def throw(s,btn='B',watch=60):
        """throw now; returns for each Butterfree the smallest miss of the ball's line (miss, az err, el err, input) and height tracks"""
        old=set(s.items()); st0=s.steps(); s.step(btn); best={k:(9e9,0,0,0) for k in 'ABC'}; ys={k:[] for k in 'ABC'}; new=None
        for i in range(watch):
            s.step(); a=s.abc(); it=s.items()
            if new is None:
                n=[k for k in it if k not in old]; new=n[0] if n else None
            for k in a: ys[k].append(a[k]['y'])
            if new in it:
                q,v,_=it[new]; w=np.linalg.norm(v)
                if w<1 or abs(q[0])+abs(q[2])<1: continue
                v=v/w
                for k in a:
                    d=np.array(a[k]['p'])-q; f=d@v; m=math.sqrt(max(0,d@d-f*f))
                    if f>0 and m<best[k][0]: best[k]=(m,dy(math.atan2(d[0],d[2]),math.atan2(v[0],v[2])),math.asin(d[1]/np.linalg.norm(d))-math.asin(v[1]),i)
        return best,ys
