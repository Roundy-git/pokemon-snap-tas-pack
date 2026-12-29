import sys; sys.path.insert(0,'/tmp/w/emu')
from oracle import *; import math,random,numpy as np
P0=sv[0x8ee0:0x9280]
def tab(fn,lo,hi):
    L=[l for l in pickle.load(open(fn,'rb')) if l[1]==1 and lo<=l[0]<=hi]; m=[l[2] for l in L]; ok=[0]+[i for i in range(1,len(m)) if m[i]>m[i-1]]
    X=[m[i] for i in ok]; Y=np.array([L[i][4] for i in ok]).T; return lambda q: np.array([np.interp(q,X,y) for y in Y])
T1=tab('/tmp/w/y1.lk',985,1260);T0=tab('/tmp/w/y2.lk',985,1260);Th=tab('/tmp/w/d0.lg',985,1300)
def eye(m,c):
    h=Th(m); return h+(T1(m)-h)*(c-.5)*2 if c>=.5 else h+(T0(m)-h)*(.5-c)*2
def photo(m,c,yaw,pit,ta,td):
    E=eye(m,c); at=(E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]+20*math.cos(pit)*math.cos(yaw))
    p=setf(P0,8,*E,*at); p=setpk(p,0,t=ta); p=setpk(p,2,t=td)
    if ta<140: p=setpk(p,1,y=778.,t=0.)
    return p
def val(r):
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    s=[1000*f(r['clr'][i])*min(1,r['clr'][i]/r['tot'][i]) if r['tot'][i]>0 else 0 for i in(0,2)]
    return 2*max(s)+min(s)+(2400 if r['score']>3500 else 0)
