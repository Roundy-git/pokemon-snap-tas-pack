from oracle import *
import math,numpy as np
RL=pickle.load(open('/srv/bz/k/lat_a5043_0.0.p','rb'))
mm=np.array([l[0] for l in RL]); EE=np.array([l[2] for l in RL]); off=np.array([-2000,0,2000.]); i4=mm>=4; EE[i4]-=off
B3=pickle.load(open('/srv/bz/k/b1a.p','rb')); B4=pickle.load(open('/srv/bz/k/b1c.p','rb'))
A=np.array([339.4,242.0,-790.2]); B=np.array([229.2,257.0,-570.3]); YA,YB=1.25,1.248
POSE={0:0,2:134,5:0,6:135,8:0,4:0,12:145}
def eye(m): return np.array([np.interp(m,mm,EE[:,i]) for i in range(3)])
def blank(): return struct.pack('>I5f',8191<<19,0,0,0,0,0)
def rec(m,yaw,pit,pks,E=None):
    """pks: list of (anim,t,pos,yaw,special)"""
    E=eye(m) if E is None else np.array(E); b,o=(B4,off) if m>=4 else (B3,0*off); e=E+o
    p=b[:8]+struct.pack('>6f',*e,e[0]+20*math.cos(pit)*math.sin(yaw),e[1]+20*math.sin(pit),e[2]+20*math.cos(pit)*math.cos(yaw))
    for a,t,q,y,s in pks: q=np.array(q)+o; p+=struct.pack('>I5f',(25<<19)|(a<<13)|(s<<8)|POSE.get(a,0),t,*q,y)
    p+=blank()*(12-len(pks)); it=b[0x140:0x140]; 
    for i in range(6): p+=b'\xff'+b[0x141+16*i:0x150+16*i]
    for i in range(32): p+=b'\xff'+b[0x1a1+16*i:0x1b0+16*i]
    return p
def aimat(m,q,E=None): c=np.array(q)-(eye(m) if E is None else E); return math.atan2(c[0],c[2]),math.asin(c[1]/np.linalg.norm(c))
