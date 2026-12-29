from pdL import *
seed=int(sys.argv[1]); L.climb.restype=ct.c_double; L.climb.argtypes=[dp,ct.c_int,ct.c_int]; L.seed.argtypes=[ct.c_ulonglong]; L.seed(seed); L.setone(0); L.setal(0,0)
Q=[]
for f in ('se_LA43_43.p','se_DV2_2.p','se_DV2_1.p'):
    try:
        for mi,r in pickle.load(open('/tmp/w/'+f,'rb')):
            if mi==2: Q+=[x for x in r if x[9]>=5700 and x[6]<-120]
    except Exception as e: pass
t0=time.time(); best={}
cur=[(x[9],x[:9].copy()) for x in Q]; print(len(cur))
for cap in (160,150,142,134,126,118,110,100):
    L.setcon(38,28,cap,1.0,-1400,-1100); new=[]
    n=0
    while time.time()-t0<6*( (160,150,142,134,126,118,110,100).index(cap)+1):
        s,q=cur[n%len(cur)]; q=np.array(q,'f8').copy(); q[6]=max(q[6],-cap); q[3]-=random.random()*12; L.climb(D_(q),2,900); v=score(q,2)[1]; new.append((v,q)); n+=1
    new.sort(key=lambda z:-z[0]); cur=new[:4]; print(cap,n,int(cur[0][0]),[round(v,2) for v in cur[0][1]],flush=True); best[cap]=cur
pickle.dump(best,open('cap_%d.p'%seed,'wb'))
