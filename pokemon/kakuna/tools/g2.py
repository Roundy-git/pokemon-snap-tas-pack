from ks import *
import sys,glob,time
tag,Tl,Th,sd,secs=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); L.sete(.04,0); mi=int(sys.argv[6]) if len(sys.argv)>6 else 3; lo,hi=(1.6,1.76) if mi==3 else (1.75,1.95)
C=[]
for f in glob.glob('/tmp/w/g_*_%d_*.p'%mi):
    for x in pickle.load(open(f,'rb'))[1]:
        if Tl<=x[4]<=Th and lo<x[0]<hi: C.append(x)
C.sort(key=lambda x:-x[11]); C=C[:24]; rng=np.random.default_rng(sd); L.search(mi,sd,-1,3,Tl,Th,lo,hi,1,np.zeros(24).ctypes.data_as(dp),1)
t=time.time(); R=[]
while time.time()-t<secs:
    x=C[min(len(C)-1,int(rng.exponential(5)))].copy(); q=x[:11].copy(); q[1]=min(1,max(0,q[1]+rng.normal(0,.05))); q[2]+=rng.normal(0,.06); q[3]+=rng.normal(0,.06); q[4]=min(Th,max(Tl,q[4]+rng.normal(0,6)))
    if rng.random()<.5:
        for i in(0,2,4): 
            if rng.random()<.4: q[5+i]=rng.choice([0,rng.uniform(0,400)])
    q=np.ascontiguousarray(q); L.climb(mi,q.ctypes.data_as(dp),6000,3,Tl,Th,lo,hi); s,ex,o=score(mi,q); R.append(np.r_[q,ex]); C.append(R[-1]); C.sort(key=lambda x:-x[11]); C=C[:24]
R=np.array(R); R=R[np.argsort(-R[:,11])]; pickle.dump((mi,R),open('/tmp/w/g_%s_%d_%d.p'%(tag,mi,sd),'wb'))
for x in R[:4]:
    s,ex,o=score(mi,x); ph=[h(i,x[5+i],x[4]) for i in range(6)]
    print(tag,int(ex),len(R),'m%.4f c%.3f yaw%.3f pit%.3f T%d'%tuple(x[:5]),[round(z) for z in eye(x[0],x[1])],'clr',o[:,3],'tot',[int(a*c/b) if b else 0 for a,b,c in o[:,:3]],'y',[round(a[0]) for a in ph],'s',x[5:11].round())
