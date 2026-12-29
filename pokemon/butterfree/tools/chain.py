import sys,time,pickle,math; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs,cam,cart
import numpy as np
dy=lambda a,b:(a-b+math.pi)%(2*math.pi)-math.pi
class T:
    def __init__(s,tag,secs=110): s.e=Biz(tag,secs=secs); s.e.step(); s.Cid=0x8020a9e8
    def C(s):
        for x in objs(s.e):
            if x['o']==s.Cid: return x
    def items(s):
        e=s.e; o=e.w(0x8004A9F8); r={}
        while o>>24==0x80 and len(r)<12:
            ud=e.w(o+0x58)
            if ud>>24==0x80: r[(o,)]=(np.array([e.rf(ud+0x20+4*j) for j in range(3)]),np.array([e.rf(ud+8+4*j) for j in range(3)]))
            o=e.w(o+4)
        return r
    def steer(s,units):
        """total stick-x units, at most 60 per input"""
        n=max(1,math.ceil(abs(units)/50)) if abs(units)>=8 else 0
        for i in range(n): s.e.step('',int(round(units/n)),0)
        return n
    def trial(s,st,units,lead,btn='B',watch=75):
        """from state: steer, wait until input `lead`, throw, watch. returns miss,azerr,time,log"""
        e=s.e; e.load(st); e.step(); e.log.clear(); n=s.steer(units)
        for i in range(max(0,lead-n)): e.step()
        old={k:v[0] for k,v in s.items().items()}; e.step(btn); best=(9e9,0,0); y=[]
        new=None
        for i in range(watch):
            e.step(); c=np.array(s.C()['p']); y.append(c[1])
            it=s.items()
            if new is None:
                k=[k for k in it if k not in old]
                if k: new=k[0]
                elif i==6: new=max(it,key=lambda k:0 if k in old and np.allclose(old[k],it[k][0]) else 1) if it else None
            if new in it and i>=3:
                q,v=it[new]; w=np.linalg.norm(v)
                if w<1 or abs(q[0])+abs(q[2])<1: continue
                v=v/w; d=c-q; f=d@v; m=math.sqrt(max(0,d@d-f*f))
                if f>0 and m<best[0]: best=(m,dy(math.atan2(d[0],d[2]),math.atan2(v[0],v[2])),i)
        return best,y
    def solve(s,st,lead,u0,tries=7,gain=-2000.):
        """secant search on stick units until C jumps; returns units"""
        P=[]; u=u0
        for k in range(tries):
            b,y=s.trial(st,u,lead); jump=max(y[i+3]-y[i] for i in range(len(y)-3)); print('   u %d miss %.0f az %.4f t %d'%(u,b[0],b[1],b[2]),'jump' if jump>12 else '','Cmax %.0f'%max(y),flush=True)
            if jump>20 or (jump>12 and b[0]<60): return u,b,y
            P.append((u,b[1]))
            if len(P)>1 and P[-1][0]!=P[-2][0] and abs(P[-1][1]-P[-2][1])>1e-4:
                g=(P[-1][0]-P[-2][0])/(P[-1][1]-P[-2][1]); g=-min(max(abs(g),200),6000)
            else: g=gain
            u=u+max(-1500,min(1500,-g*b[1]*-1)) if False else u+max(-1500,min(1500,g*b[1]))
            u=int(u)
            if any(u==p[0] for p in P): u+=10
        return None,b,y
