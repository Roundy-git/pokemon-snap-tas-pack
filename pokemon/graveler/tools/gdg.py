import sys; sys.path.insert(0,'/tmp/w/emu')
import oraclev as O; from oraclev import *; import math,random,numpy as np
from scipy.interpolate import CubicSpline
B0=sv[0x6360:0x6360+0x3a0]; GR=(0,3,4)  # behaviors 1.. order in photo
def _clean():
    b=B0
    b=setpk(b,1,y=9000.); b=setpk(b,2,y=9000.); return b
B1=_clean()
RC=(1735.3,-1103.0); GY=-550.05
L=pickle.load(open('/tmp/w/gm_b.p','rb')); CS={}
for c in(0,.25,.5,.75,1):
    d={}
    for l in L:
        k,m=l[1],l[2]
        if k==3 and l[0]>12 and abs(m[1]-c)<.02 and m[0]<.999: d[m[0]]=(m[3],m[4],m[5])
    ks=sorted(d); CS[c]=CubicSpline(ks,[d[q] for q in ks]); KR=(ks[0],ks[-1])
def eye(mt,cp,bob=100.):
    i=min(3,int(cp*4)); a,b=i/4,(i+1)/4; w=(cp-a)*4; p=CS[a](mt)*(1-w)+CS[b](mt)*w; return p[0],p[1]+bob,p[2]
def pk(p,i,an,t,x,y,z,yaw,sp=9,pose=0):
    o=0x20+24*i; return p[:o]+struct.pack('>I6f'[:2]+'5f',(75<<19)|(an<<13)|(sp<<8)|pose,t,x,y,z,yaw)+p[o+24:]
def photoE(E,yaw,pit,G):
    """G: list of 3 (an,t,x,y,z,yaw)"""
    at=(E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    p=setf(B1,8,*E,*at)
    for i,g in zip(GR,G): p=pk(p,i,*g)
    return p
