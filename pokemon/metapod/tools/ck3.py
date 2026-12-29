import sys; sys.argv=['x','1','1']
from jo import *
def dd(q,e,a):
    s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a_,t) for a_,t,y in q))
    for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
    s_['_a'][0][...]=s_['mats']; return fast(s_,e,a,m)
for n in ('Y0','Y1'):
    log,r=pickle.load(open(n+'.r','rb')); Q=replay(log); f=struct.unpack('>8f',r[3][1][1][:32]); q=pose_of(Q.m)
    for dy in (-.05,-.01,-.001,0,.001,.01,.02,.05,.1):
        e=np.array(f[2:5],np.float32);a=np.array(f[5:8],np.float32); e[1]+=dy;a[1]+=dy; d=dd(q,e,a); print(n,dy,d.total,list(d.clr)[:4],list(d.tot)[:4],list(d.wide)[:4],[d.px[i] for i in range(4)])
    print('game',r[3][2]['wide'][:5],r[3][2]['px'][:5])
