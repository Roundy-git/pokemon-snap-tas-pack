import sys; sys.path[:0]=['/srv/bz/score','/srv/sim/s']
from rr import *
import score as _sc, lib as _lib
def prun(B,n=2): return _sc.prun(B,n=n)
def recm(E,yaw,pit,M,order=None):
    E=np.array(E)-np.array([-7000.,0,1000.]); A=E+20*np.array([math.sin(yaw)*math.cos(pit),math.sin(pit),math.cos(yaw)*math.cos(pit)])
    return _lib.record(2,4,E,A,[dict(id=4,anim=int(an),time=float(t),pos=(x+7000,y,z-1000),yaw=yw,pose=106 if an==8 else 0) for x,y,z,yw,an,t in M])
