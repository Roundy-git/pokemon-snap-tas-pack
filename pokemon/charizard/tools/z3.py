from oracle import *
import numpy as np
A=sv[0xc60:0xc60+0x3a0]; B=sv[0x14c00:0x14c00+0x3a0]
def show(p):
    o,z=prun([p],dump=True,n=1)[0]; b=np.frombuffer(z,'>u2').reshape(-1,48,64); cur=b[1]; pk=b[2]; bef=b[14]
    m=pk!=0xfffc; clr=m&(pk==cur)&(bef!=cur)
    print(o['score'],o['px'][0],o['clr'][0],o['tot'][0])
    for y in range(48): print(''.join('#' if clr[y,x] else 'X' if m[y,x] else '.' for x in range(64)))
def orbit(p,scale=1,dyaw=0,dx=0,dy=0,t=None):
    """scale distance from Charizard, shift aim (deg), optional anim time"""
    e=np.array(struct.unpack('>3f',p[8:20]));a=np.array(struct.unpack('>3f',p[20:32])); c=np.array(getpk(p,0)[1:4])
    d=a-e; L=np.linalg.norm(d); e2=c+(e-c)*scale
    yaw=np.arctan2(d[0],d[2])+np.radians(dx); pit=np.arcsin(d[1]/L)+np.radians(dy)
    a2=e2+L*np.array([np.sin(yaw)*np.cos(pit),np.sin(pit),np.cos(yaw)*np.cos(pit)])
    p=setf(p,8,*e2,*a2)
    if t is not None: p=setpk(p,0,t=t)
    return p
if __name__=='__main__': show(A); show(B)
