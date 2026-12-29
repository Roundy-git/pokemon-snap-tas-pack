from c2 import *; import math
A=0x80;B=0x40;Z=0x20;CD=0x400
def items(e):
    o=e.w(0x8004A9E8+16); r=[]
    while o and len(r)<20:
        do=e.w(o+0x48)
        if do>>24==0x80: r.append([round(x) for x in pos(e,do)[0]])
        o=e.w(o+4)
    return r
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
class Bot:
    def __init__(s,e): s.e=e; s.py=0
    def view(s,S):
        E,Q=S['eye'],S['at']; d=[Q[i]-E[i] for i in range(3)]
        return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20)))
    def aim(s,S,yaw,pitch,gain=170):
        cy,cp=s.view(S); ey=wrap(yaw-cy); ep=pitch-cp
        cl=lambda v:int(max(-80,min(80,v)))
        x=cl(-ey*gain); y=cl(-ep*gain)
        if abs(x)<10 and abs(ey)>.01: x=int(math.copysign(12,x or -ey))
        if abs(y)<10 and abs(ep)>.01: y=int(math.copysign(12,y or -ep))
        return ((x&255)<<16)|((y&255)<<24),ey,ep
G=1.24; V=50.
class Thrower(Bot):
    def __init__(s,e): super().__init__(e); s.ix=s.iy=0; s.last=None
    def solve(s,S,T):
        """look yaw/pitch so a thrown item lands on T"""
        E=S['eye']; cv=(0,0)
        if s.last:
            L=s.last; n=S['f']-L['f']; dv=[(E[i]-L['eye'][i])/max(1,n) for i in(0,2)]
            if math.hypot(*dv)<15: cv=dv
        s.last=S; dx,dy,dz=T[0]-E[0],T[1]-E[1],T[2]-E[2]; tf=math.hypot(dx,dz)/42
        p=.2
        for _ in range(6):
            hx,hz=dx-cv[0]*tf,dz-cv[1]*tf; d=math.hypot(hx,hz)
            k=G*d*d/(2*V*V); disc=d*d-4*k*(k+dy)
            if disc<0: return None
            t=(d-math.sqrt(disc))/(2*k); p=math.atan(t); tf=d/(V*math.cos(p))
        return math.atan2(hx,hz),p
    def track(s,S,yaw,pl):
        cy,cp=s.view(S); ey=wrap(yaw-cy); ep=pl-cp
        if abs(ey)<.25: s.ix=max(-40,min(40,s.ix+ey*25))
        else: s.ix=0
        if abs(ep)<.25: s.iy=max(-40,min(40,s.iy+ep*25))
        else: s.iy=0
        cl=lambda v:int(max(-80,min(80,v)))
        x=cl(-(ey*170+s.ix)); y=cl(-(ep*170+s.iy))
        return ((x&255)<<16)|((y&255)<<24),ey,ep
class T2(Bot):
    def __init__(s,e): super().__init__(e); s.ix=s.iy=0
    def cur(s,S):
        e=s.e; g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=S['eye']; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2])
        return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
    def solve(s,S,T,k=2):
        e=s.e; E=S['eye']; cv=[e.rf(0x80382CA0+4*i) for i in range(3)]
        dx,dy,dz=[T[i]-E[i] for i in range(3)]; tf=math.hypot(dx,dz)/42
        for _ in range(6):
            hx,hz=dx-cv[0]*tf,dz-cv[2]*tf; yy=dy-cv[1]*tf; d=math.hypot(hx,hz)
            q=G*d*d/(2*V*V); disc=d*d-4*q*(q+yy)
            if disc<0: return None
            p=math.atan((d-math.sqrt(disc))/(2*q)); tf=d/(V*math.cos(p))
        return math.atan2(hx,hz),p
    def track(s,S,yaw,p):
        cy,cp=s.cur(S); ey=wrap(yaw-cy); ep=p-cp
        s.ix=max(-40,min(40,s.ix+ey*12)) if abs(ey)<.2 else 0
        s.iy=max(-40,min(40,s.iy+ep*12)) if abs(ep)<.2 else 0
        cl=lambda v:int(max(-80,min(80,v)))
        x=cl(-(ey*130+s.ix)); y=cl(-(ep*130+s.iy))
        return ((x&255)<<16)|((y&255)<<24),ey,ep
