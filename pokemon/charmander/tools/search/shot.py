import sys; sys.path.insert(0,'/tmp/w/emu')
from drv import *
def scan(P,Tz,yaw,pit,T1,T2):
    """zoom at Tz facing (yaw,pit); returns per step list (T,score,yaw,pit,clr)"""
    P.aimat(yaw,pit,Tz); R=[]
    while P.T()<T2:
        P.step('Z'); T=P.T()
        if T>=T1 and (not R or R[-1][0]!=T):
            M=mons(capS(P)[0]); E=np.array(P.pe[0]); v,o=pano(E,M)
            R.append((T,v,o[1],o[2],o[4:10].astype(int).tolist(),o[10:16].astype(int).tolist(),int(o[3]),gp(P)))
    return R
def shoot(P,Tz,yaw0,pit0,yaw,pit,Tp,png=None):
    P.aimat(yaw0,pit0,Tz); cam=lambda:view(P.e)[1:]
    px=py=0
    while P.T()<Tp:
        k=P.T()-Tz; y,p=cam(); 
        if k<9: P.step('Z'); continue
        ex=-wr(yaw-y)/.0003125; ey=(pit-p)/.0001875; x=max(-70,min(70,ex*.5)); v=max(-70,min(70,ey*.5)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
        P.step('Z',int(x) if abs(x)>=7 else (int(math.copysign(7,ex)) if abs(ex)>5 else 0),int(v) if abs(v)>=7 else (int(math.copysign(7,ey)) if abs(ey)>5 else 0))
    er=(wr(yaw-cam()[0]),pit-cam()[1]); P.step('Z A'); P.step('Z A')
    for i in range(6): P.step('Z')
    b=bytes(P.e.rd(0x800B0598,0x3a0)); 
    if png: P.e.shot(png)
    return b,er
