import sys; sys.argv=['x','1','1']
import jo; from jo import *
sys.path.insert(0,'/srv/bz/score'); from score import prun
from lib import record
log,r=pickle.load(open('Y0.r','rb')); Q=replay(log); q=pose_of(Q.m); e=np.array(Q.z.eye[:],np.float32); e[1]-=.394; w,p=Q.yaw()
def rec(q): return record(3,3,e,at_of(e,w,p),[dict(id=11,anim=q[k][0],time=float(q[k][1]),pos=(PM[k][0],q[k][2],PM[k][1]),yaw=PM[k][2]) for k in range(4)])
def simr(q):
    s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,y in q))
    for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
    s_['_a'][0][...]=s_['mats']; return fast(s_,e,at_of(e,w,p),m)
L=[]
for t in (0,8,16,20,23,24,25,26,27,28,30,36): z=list(q); z[0]=(0,t,2.124); z[2]=(0,t,2.124); L.append((t,'low',z))
for t in (16,17): z=list(q); z[1]=(1,t,338.7); L.append((t,'M2',z))
R=prun([rec(z) for t,n,z in L],n=2)
for (t,n,z),g in zip(L,R): d=simr(z); print(n,t,'game',g['score'],g['clr'][:4],g['tot'][:4],'sim',d.total,list(d.clr)[:4],list(d.tot)[:4])
