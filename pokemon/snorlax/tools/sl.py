from oracle import *; import math,pickle,numpy as np
fl=24/math.tan(math.radians(15)); snor=sv[0xcc80:0xcc80+0x3a0]; SP=(-230.643,100.,-14.092)
L=pickle.load(open('/tmp/w/snlog.p','rb'))
PATH=[]
for s in L:
    q=[q for q in s['p'] if q['id']==143]
    if q and abs(q[0]['P'][0]+230.64)<1: PATH.append(s['eye'])
PATH=[p for i,p in enumerate(PATH) if i==0 or math.dist(p,PATH[i-1])>.5]
_c=[0]
for a,b in zip(PATH,PATH[1:]): _c.append(_c[-1]+math.dist(a,b))
def at_x(x):
    for a,b in zip(PATH,PATH[1:]):
        if a[0]<=x<=b[0]: k=(x-a[0])/(b[0]-a[0]); return tuple(a[i]+k*(b[i]-a[i]) for i in range(3))
def aim_px(E,T,px,py):
    dx,dy,dz=[T[i]-E[i] for i in range(3)]; n=math.sqrt(dx*dx+dy*dy+dz*dz); u=(px-32)/fl; v=(24-py)/fl
    yaw=math.atan2(dx,dz)+math.atan(u); pit=math.asin(dy/n)-math.atan(v)
    for _ in range(12):
        f=(math.cos(pit)*math.sin(yaw),math.sin(pit),math.cos(pit)*math.cos(yaw)); r=(-math.cos(yaw),0,math.sin(yaw)); w=(-math.sin(pit)*math.sin(yaw),math.cos(pit),-math.sin(pit)*math.cos(yaw))
        D=sum(a*b for a,b in zip((dx,dy,dz),f)); X=(dx*r[0]+dz*r[2])/D; Y=(dx*w[0]+dy*w[1]+dz*w[2])/D
        yaw+=(X-u)*-1*-1 if False else -(X-u)*-1*-1*0; 
        yaw-= (X-u)*1.0; pit+=(Y-v)
    return tuple(E[i]+20*f[i] for i in range(3)),(X*fl+32,24-Y*fl)
hid=setpk(setpk(setpk(snor,0,y=-3000.),1,y=-3000.),3,y=-3000.)
def face(E): return math.atan2(E[0]-SP[0],E[2]-SP[2])
def mk(E,rel,t,px=32,py=40.,b=hid):
    at,_=aim_px(E,SP,px,py); return setpk(setf(b,8,*E,*at),2,t=float(t),yaw=(face(E)+rel if rel is not None else 2.7120))
def S(a): return a['score'],a['clr'][2],a['px'][2],a['tot'][2]
