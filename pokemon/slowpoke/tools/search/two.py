import sys; sys.path[:0]=['/tmp/w/emu','/tmp/w']
from oracle import *; from gm import ground; import numpy as np,math,time
P0=sv[0x6aa0:0x6aa0+0x3a0]; W2=np.array([6000,0,-3500.])
A=pickle.load(open('/srv/bz/s/rail0.p','rb'));B=pickle.load(open('/srv/bz/s/rail1.p','rb'))
def tb(L): 
    m=np.array([q[0] for q in L]); u=np.r_[True,np.diff(m)>1e-7]; return m[u],np.array([[x+y for x,y in zip(q[2],q[3])] for q in L])[u]
mA,eA=tb(A);mB,eB=tb(B); eB=np.stack([np.interp(mA,mB,eB[:,k]) for k in range(3)],1)
def eye(m,l): 
    f=lambda E:np.array([np.interp(m,mA,E[:,k]) for k in range(3)]); return f(eA)*(1-l)+f(eB)*l
Z=np.load('/tmp/w/reg.npz'); RA,RB=Z['a'],Z['b']  # reachable masks (S1, S2)
def inR(R,x,z): 
    i,j=int(round(x/20)),int(round((z+10500)/20)); return 0<=j<R.shape[0] and 0<=i<R.shape[1] and R[j,i]
def mk(q):
    """q: m,lat,yaw,pit,t,x,z,ry  S2 fishing at E2, S1 anywhere"""
    m,l,y,p,t,x,z,ry=q; E=eye(m,l)-W2; h=ground(x,z)[0]
    r=setf(P0,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
    for i in(0,1): r=setf(r,0x24+24*i,t)
    return r[:0x20+48]+struct.pack('>I5f',(79<<19),10.,x-W2[0],h,z-W2[2],ry)+r[0x20+72:]
f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
def val(z):
    s=[1000*f(z['clr'][i])*min(1,z['clr'][i]/z['tot'][i]) if z['tot'][i]>0 else 0 for i in(0,2)]
    if z['score']<3500: return z['score']*.5+ min(z['clr'][2],50)
    return 2400+2*s[0]+s[1]
E2=np.array((5480,-1544.5)); E1=np.array((4778.3,-3833.9)); Y1=None
def geo(q,role=0):
    """angles of second relative to view centre (yaw), + = outside frame"""
    E=eye(q[0],q[1]); b=math.atan2(q[5]-E[0],q[6]-E[2]); return abs((b-q[2]+math.pi)%(2*math.pi)-math.pi)
