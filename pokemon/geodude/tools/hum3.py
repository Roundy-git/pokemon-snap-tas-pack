from hum import *
k=int(sys.argv[1]); rng=np.random.default_rng(k); print_=[]
for nB in range(142,153)[k::4]:
    r=(0,)
    t=time.time()
    while time.time()-t<16:
        nA=int(rng.integers(33,46)); q=[.9374+rng.normal(0,.002),np.clip(.13+rng.normal(0,.05),0,.3),rng.uniform(-10,10),2.92+rng.normal(0,.04),-.0145+rng.normal(0,.01)]; b=best(q,nA,nB); r=max(r,(b[0],nA,b[1]))
    print(nB,round(r[0]),r[1],[round(v,4) for v in r[2]],odds(r[2],r[1],nB,.0044),flush=True)
