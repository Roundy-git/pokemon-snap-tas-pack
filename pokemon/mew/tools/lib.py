import sys,math,struct; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
O='/srv/bz/w/'
AN={0x8012eff0:'idle(X)',0x801368f0:'spin(X)',0x801358a0:'appear(X)',0x80133040:'flee(X)',0x8012c9e0:'149',0x8012d700:'150',0x80131d30:'151',0x8012fb60:'152'}
class B(Biz):
    def mew(s):
        g=s.w(0x8034AB94)
        if not 0x80000000<g<0x80800000: return None
        p=s.w(g+0x58); d=s.w(s.w(g+0x48)+0x4c) if s.w(g+0x48) else 0
        pos=[s.rf(p+0x100+4*i) for i in range(3)]
        return dict(g=g,p=p,hid=s.w(g+0x50)&1,tang=s.w(p+0x10),an=AN.get(s.w(p+0x80),hex(s.w(p+0x80))),pos=pos,h1=s.w(0x8034AE48),h2=s.w(0x8034AE4C),gate=s.w(0x8034AF38))
    def bub(s):
        g=s.w(0x8034AB98)
        if not 0x80000000<g<0x80800000: return None
        return dict(hid=s.w(g+0x50)&1)
    def cam(s):
        c=s.w(0x80382C30); return [s.rf(c+0x3c+4*i) for i in range(6)]
    def cnt(s): return s.w(0x800AC0E0)
    def dirn(s): return struct.unpack('>i',s.rd(0x80382C38-0x38+0,4))[0]
    def track(s,btn='Z'):
        m=s.mew(); E=s.cam(); dx,dy,dz=[E[i+3]-E[i] for i in range(3)]
        cy=math.atan2(dx,dz); cp=math.asin(max(-1,min(1,dy/math.sqrt(dx*dx+dy*dy+dz*dz))))
        tx,ty,tz=[m['pos'][i]-E[i] for i in range(3)]
        ey=(math.atan2(tx,tz)-cy+math.pi)%(2*math.pi)-math.pi; ep=math.atan2(ty,math.hypot(tx,tz))-cp
        f=lambda v:int(max(-70,min(70,v))); x=f(-ey/0.0003125*0.12); y=f(ep/0.0001875*0.12)
        if abs(x)<8: x=0 if abs(x)<3 else int(math.copysign(8,x))
        if abs(y)<8: y=0 if abs(y)<3 else int(math.copysign(8,y))
        s.step(btn,x,y); return ey,ep
    def photo(s,i):
        r=s.rd(0x800B0598+0x3a0*i,0x3a0); L=[]
        for k in range(12):
            w=struct.unpack('>i',r[0x20+24*k:0x24+24*k])[0]; id=w>>19
            if id<0: break
            L.append((id,(w>>13)&63,(w>>8)&31,w&255))
        return r,L
