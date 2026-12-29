from real import *
import sys
e=(0.,1290.,0.)
def one(t,yr,D=450,h=290):
    e=(0.,1000.+h,0.); M=[dict(id=132,anim=7,time=t,pose=14,pos=(0.,1000.,float(D)),yaw=yr)]; s,m=compose('cave',1,M,(EX[0],1000.+h,EX[1]))
P0=(-880.,820.); D=450.
def sc(t,rel,D=450.,h=290.,d=-0.88):
    e=(P0[0]-D*math.sin(d),1000.+h,P0[1]-D*math.cos(d)); M=[dict(id=132,anim=7,time=t,pose=14,pos=(P0[0],1000.,P0[1]),yaw=(d+rel)%(2*math.pi))]; s,m=compose('cave',1,M,e); b=(0,)
    for p in np.arange(-.45,-.2,.05): r=fast(s,e,at_of(e,d,p),m); b=max(b,(r.size,r.clr[0],r.tot[0],round(float(p),2),r.total))
    return b
print('time',[(t,sc(t,3.1)[:4]) for t in (59,60,61,61.6,62,62.4,62.8,63.2,64,65,66)])
print('rel ',[(round(a,1),sc(62.6,a)[:2]) for a in np.arange(0,6.3,.52)])
print('dist',[(D,sc(62.6,3.1,D)[:2]) for D in (380.,410.,440.,470.,500.,530.)])
print('h',[(h,sc(62.6,3.1,450.,h)[:2]) for h in (230.,250.,270.,290.,310.,330.)])
