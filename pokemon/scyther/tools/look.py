from base import *
import time,pickle
def ang(e):
    M=cam(e); d=[M[i+3]-M[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20))),M[:3]
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
def stick(e,tgt,lim=70,z=False):
    y,p,E=ang(e); c=[tgt[i]-E[i] for i in range(3)]; L=math.sqrt(sum(v*v for v in c)); ey=wrap(math.atan2(c[0],c[2])-y); ep=math.asin(c[1]/L)-p
    K=500 if z else 160
    f=lambda v:0 if abs(v)<.004 else int(max(-lim,min(lim,v*K+(7 if v>0 else -7))))
    return -f(ey),f(ep),ey,ep,L
def scy(e,n=-1):
    s=[x for x in objs(e) if x['id']==123]; return s[n] if s else None
def items(e):
    o=e.w(0x8004A9F8); r=[]; k=0
    while o>>24==0x80 and k<12:
        k+=1; ud=e.w(o+0x58); m=e.w(o+0x48)
        if ud>>24==0x80 and m>>24==0x80: r.append((o,e.rd(ud,4).hex(),[round(e.rf(m+0x1C+4*i),1) for i in range(3)],[round(e.rf(ud+8+4*i),2) for i in range(3)]))
        o=e.w(o+4)
    return r
def coll(e,x): ud=e.w(x['o']+0x58); return [round(e.rf(ud+0x100+4*i),1) for i in range(3)],e.rf(ud+0x58)
GT=0x80382C1C
def aimdir(e):
    M=cam(e)[:3]; d=[e.rf(GT+4*i)-M[i] for i in range(3)]; d[1]+=100; L=math.sqrt(sum(v*v for v in d)); return math.atan2(d[0],d[2]),math.asin(d[1]/L),M
def ballsol(E,tgt,hi=False,V=50.):
    dx,dz=tgt[0]-E[0],tgt[2]-E[2]; L=math.hypot(dx,dz); h=tgt[1]-E[1]; best=None
    a=-1.0
    prev=None; sols=[]
    while a<1.3:
        n=L/(.5*V*math.cos(a)); y=.5*V*math.sin(a)*n-.15*n*(n+1); g=y-h
        if prev is not None and prev[1]*g<=0: sols.append((a,n))
        prev=(a,g); a+=.002
    return math.atan2(dx,dz),(sols[-1] if hi else sols[0]) if sols else None
def aimstick(e,tgt,lim=70,hi=False):
    y,p,E=aimdir(e); yw,s=ballsol(E,tgt,hi)
    if s is None: return 0,0,9,9,0
    ey=wrap(yw-y); ep=s[0]-p; f=lambda v,K:0 if abs(v)<.003 else int(max(-lim,min(lim,v*K+(7 if v>0 else -7))))
    return -f(ey,220),f(ep,220),ey,ep,s[1]
def wr(e,a,v): return e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v))
def quick(x): return ([round(v,1) for v in x['p']],round(x['yaw'],3),round(x['t'],2),hex(x['an'])[-4:]) if x and x['p'] else None
