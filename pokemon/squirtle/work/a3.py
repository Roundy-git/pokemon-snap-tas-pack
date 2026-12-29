from base import *
import time; t0=time.time()
T={8:[0,4,8,12,16,20,24,28,32,36],7:list(range(0,64,8)),0:[0,10,20,30],2:list(range(0,32,4)),1:[0,16],3:[8,20,32,44],5:[24],6:[16,32,48]}
L=[(27,a,float(t)) for a in T for t in T[a]]; poses(L,'valley'); print('poses',time.time()-t0,flush=True)
S1=(684.45,1529.9)
E=np.load('/srv/v/road1.npy'); q=E[E[:,4]==1]; e=q[np.hypot(q[:,0]-S1[0],q[:,2]-S1[1]).argmin()][:3]
terrain('valley',1,tuple(e))
def rel(i,t,yaw,d):
    # shrew on flat-ish place at distance d from eye e towards S1
    v=np.array([S1[0]-e[0],S1[1]-e[2]]); v/=np.hypot(*v); x,z=e[0]+v[0]*d,e[2]+v[1]*d; y=gh(x,z,1); 
    s,m=compose('valley',1,[dict(id=27,anim=i,time=t,pos=(x,y,z),yaw=math.atan2(-v[0],-v[1])+yaw,pose=0)],tuple(e)); r=fast(s,e,at_of(e,*angles(e,(x,y+60,z))),m); return r.clr[0],r.tot[0]
for d in (300,380,430,476,520,600):
    print(d,'emerge',[rel(8,float(t),0,d) for t in T[8]],'eat',[rel(7,float(t),0,d)[0] for t in T[7][::2]],'side',[rel(7,float(t),1.57,d)[0] for t in T[7][::2]],'idle',rel(0,0.,0,d)[0])
for y in np.arange(0,6.28,.785): print('emerge yaw %.2f'%y,[rel(8,float(t),y,476)[0] for t in T[8]],'eat',[rel(7,float(t),y,476)[0] for t in T[7]])
