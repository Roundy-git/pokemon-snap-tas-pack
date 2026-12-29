# lt.py LOGS T0 T1 dT secs [n]: best single throw for each landing time along the recorded walk
from sq3 import *
def g1(a):
    s0,q0,T,secs,seed=a; u=np.zeros(12); b=np.zeros(24); s=C.seqopt3(seed,secs,P_(s0),1,q0,.00008,0.,.05,0.,0.,P_(u),P_(b))
    if s<5600: return s,0,T,u[:3],None,b
    t,v=cam([tuple(b[4+5*i:9+5*i]) for i in range(3)],b[0]-.02,b[0]+.02,0,.35,85.3,114.7,250,500); return s,t,T,u[:3],v,b
if __name__=='__main__':
    lg=sys.argv[1]; T0,T1,d=map(int,sys.argv[2:5]); secs=float(sys.argv[5]); J=[]
    for T in range(T0,T1,d):
        s0,f=s0of(lg,T); J.append((s0,f['q'][0]+.02,f['T'],secs,T))
    with mp.Pool(4) as p: r=p.map(g1,J,1)
    print(' '.join('%d:%d'%(a[2],a[1]) for a in r)); r.sort(key=lambda a:-a[1])
    for a in r[:4]: print('T',a[2],'apple',a[3][1:].round(1).tolist(),'photo at +',a[5][2]); show(a[1],a[4])
