from hum import *
k=int(sys.argv[1]); J=[('bob',b) for b in (-10,-6,-2,2,6,10)]+[('m',m) for m in (.934,.9355,.937,.9385,.940,.942)]+[('cp',c) for c in (0,.06,.1,.18,.24,.3,.4)]
rng=np.random.default_rng(k)
for nm,x in J[k::4]:
    r=(0,); t=time.time(); 
    while time.time()-t<14:
        q=[rng.uniform(.935,.941),rng.uniform(.03,.25),rng.uniform(-10,10),2.92+rng.normal(0,.03),-.0145+rng.normal(0,.01)]; l=[.930,0,-10.3]; h=[.945,.45,10.3]; j='m cp bob'.split().index(nm); q[j]=x; l[j]=x-1e-6; h[j]=x+1e-6
        nA=int(rng.integers(36,43)); z=da(q); v=L.polish(1,z,ia([ia_[nA],ib_[147]]),1500,3.,1.,da(l),da(h),ia([ia_[37]]*2),ia([ib_[147]]*2)); r=max(r,(v,nA,list(z)[:5]),key=lambda a:a[0])
    print(nm,x,round(r[0]),r[1],[round(v,4) for v in r[2]],flush=True)
