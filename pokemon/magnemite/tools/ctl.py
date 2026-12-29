from lib2 import *
def cross(e):
    t=[e.rf(0x80382C1C+4*i) for i in range(3)]; s=st(e); d=[t[i]-s['eye'][i] for i in range(3)]; h=math.hypot(d[0],d[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],h),s
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
class Ctl:
    """smooth stick control of the crosshair; records inputs"""
    def __init__(s,e): s.e=e; s.x=s.y=0; s.log=[]
    def step(s,b='',x=0,y=0,slew=6):
        x=max(s.x-slew,min(s.x+slew,x)); y=max(s.y-slew,min(s.y+slew,y)); s.x,s.y=int(round(x)),int(round(y)); s.e.step(b,s.x,s.y); s.log.append((b,s.x,s.y))
    def aim(s,yaw,pit,tol=.006,n=150,hold=0,b=''):
        """drive crosshair to (yaw,pit)"""
        for i in range(n):
            cy,cp,t=cross(s.e); ey,ep=wrap(yaw-cy),pit-cp
            if abs(ey)<tol and abs(ep)<tol and i>=hold: return True,i
            f=lambda err:0 if abs(err)<.003 else math.copysign(min(76,max(17,abs(err)*620)),err)
            s.step(b,-f(ey),f(ep))
        return False,(ey,ep)
    def trk(s,yaw,pit,b='',mx=76,dead=.004):
        cy,cp,t=cross(s.e); f=lambda err:0 if abs(err)<dead else math.copysign(min(mx,max(17,abs(err)*620)),err)
        s.step(b,-f(wrap(yaw-cy)),f(pit-cp))
