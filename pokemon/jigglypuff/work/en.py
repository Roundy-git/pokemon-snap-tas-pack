# real recorded states of the three (every logged step), best combinations of times
import jo; from jo import *
from per import ser
O={'s':('s8024ee10',3360,3358,5,12,26),'5':('s802372c8',3524,3521,3,0,24),'6':('s80229240',3772,3770,3,0,24)}
ST={}
for k,(o,a,z,an,sp,po) in O.items():
    T,X=ser(o,a,4797); ST[k]=[(int(t)-z,dict(id=39,anim=an,time=round(float(x[4])*2)/2%N[an],pos=tuple(x[:3]),yaw=float(x[3]),spec=sp,pose=po)) for t,x in zip(T,X)]
def one(a):
    k,i,m=a; t,q=ST[k][i]; e=eye(m,0); s,mt=compose('cave',4,[q],e); c=centres(s)[0]; y,p=angles(e,c); r=fast(s,e,at_of(e,y,p),mt); return r.clr[0] if r.clr[0]>=r.tot[0] else 0
def best(a):
    i,j,k,secs=a; Q=[ST['s'][i][1],ST['5'][j][1],ST['6'][k][1]]; B=(0,)
    for m in(.385,.395,.405,.415):
        e=eye(m,0); s,mt=compose('cave',4,Q,e); q=best_aim(s,mt,e,seeds=[(-1.36,-.02),(-1.34,-.08)],grid=1.2,top=2,steps=(.7,.35,.17,.08))
        if q[0]>B[0]: B=(q[0],m,q[1],q[2])
    return (B,ST['s'][i][0],ST['5'][j][0],ST['6'][k][0],i,j,k)
if __name__=='__main__':
    t0=time.time(); R={}
    with Pool(4) as p:
        for k in 's56':
            v=np.max([p.map(one,[(k,i,m) for i in range(len(ST[k]))],chunksize=20) for m in(.395,.41)],0); R[k]=v; i=np.argsort(-v)[:14]; print(k,len(v),[(ST[k][x][0],ST[k][x][1]['time'],int(v[x])) for x in i],round(time.time()-t0),flush=True)
        lo={'s':400,'5':0,'6':0}
        C={k:[i for i in np.argsort(-R[k]) if ST[k][i][0]>=lo[k]][:n] for k,n in(('s',12),('5',10),('6',10))}
        J=[(i,j,k,0) for i in C['s'] for j in C['5'] for k in C['6']]
        out=[]
        for r in p.imap_unordered(best,J,chunksize=4):
            out.append(r)
            if time.time()-t0>95: p.terminate(); break
    out.sort(key=lambda r:-r[0][0]); print(len(out),'of',len(J)); [print(r) for r in out[:12]]; pickle.dump((R,out),open('/srv/jp/en.p','wb'))
