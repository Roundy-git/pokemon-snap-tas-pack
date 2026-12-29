import sys,pickle,math; sys.path[:0]=['/srv/bz','/tmp/w/emu','/srv/lp']
from biz import *; from idx import *; import c2
from c2 import snap
def pokes(e):
    o=e.w(0x8004A9E8+12); r=[]; n=0
    while o>>24==0x80 and n<60:
        n+=1; ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80 and e.w(ud)==131:
            P,Y=c2.pos(e,do); r.append(dict(obj=o,id=131,P=P,Y=Y,t=e.rf(o+0x4c),flags=e.w(o+0x50),ud=[e.w(ud+4*i) for i in range(40)]))
        o=e.w(o+4)
    return r
c2.pokes=pokes
from bot import Bot,wrap
KY=0.0003125; KP=0.0001875
class Ride:
    def __init__(s,tag,state,X=None,secs=900):
        s.e=Biz(tag,secs=secs); s.e.step(); s.e.load(state); s.e.f=0; s.B=Bot(s.e); s.M=0x80366BA4; s.sx=s.sy=0.; s.S=None; s.lsz=-1; s.log=[]; s.X=X; s.idx()
    def ls(s): return s.e.w(0x80040CF4)
    def idx(s):
        v=s.e.w(0x80040F40)
        if s.X is None: s.X=[v,walk(1,v)]
        if v!=s.X[0]: s.X[1]+=walk(s.X[0],v); s.X[0]=v
        return s.X[1]
    def mt(s): q=s.e.w(s.M+8); return s.e.w(q)+s.e.rf(s.M) if q>>24==0x80 else 0
    def lap(s): return {p['ud'][0x22]:p for p in s.S['p'] if p['id']==131}
    def photos(s): return sum(s.e.w(0x800B0598+0x3a0*i) not in(0,0xfe000000) for i in range(6))
    def step(s,b='',tgt=None,vmax=45,slew=3):
        """tgt=(yaw,pitch) or None. stick is slew limited"""
        wx=wy=0.
        if tgt:
            cy,cp=s.B.view(s.S); ey=wrap(tgt[0]-cy); ep=tgt[1]-cp
            wx=-ey/KY/14; wy=ep/KP/14; cl=lambda v:max(-vmax,min(vmax,v)); wx,wy=cl(wx),cl(wy)
            s.err=(ey,ep)
            wx=0 if abs(ey)<.002 else (math.copysign(max(8,abs(wx)),wx)); wy=0 if abs(ep)<.002 else math.copysign(max(8,abs(wy)),wy)
        s.sx+=max(-slew,min(slew,wx-s.sx)); s.sy+=max(-slew,min(slew,wy-s.sy))
        x,y=round(s.sx),round(s.sy); s.e.step(b,x,y); s.log.append((b,x,y)); s.idx()
    def scan(s): s.S=snap(s.e); return s.lap()
    def at(s,p,up=430,dy=0.,dp=0.):
        P=p['P'];E=s.S['eye']; d=math.hypot(P[0]-E[0],P[2]-E[2]); return math.atan2(P[0]-E[0],P[2]-E[2])+dy,math.atan2(P[1]+up-E[1],d)+dp
    def foc(s,p): return bool(s.e.w(0x803AE758)) and s.e.w(0x803AE75C)==p['obj']
