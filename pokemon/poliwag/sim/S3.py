from S import *
import time,glob
def job(a):
    seed,T=a; t=time.time(); out=[]; k=0
    while time.time()-t<T*.7: k+=1; out.append(run(seed*1000+k,9))
    pool=[r for f in glob.glob('/srv/pw/s/res*.p') for r in pickle.load(open(f,'rb')) if r[0]>5950]; rng=np.random.default_rng(seed)
    top=out+[pool[i] for i in rng.permutation(len(pool))[:4]]; top.sort(key=lambda a:-a[0]); top=top[:6]; n=0
    while time.time()-t<T:
        s,v=top[n%len(top)]; n+=1; s2,v2=run(seed*7777+n,2,v)
        if s2>s: top[(n-1)%len(top)]=(s2,v2)
    return top
if __name__=='__main__':
    import multiprocessing as mp
    s0=int(sys.argv[1])
    with mp.Pool(4) as p: r=sum(p.map(job,[(s0+i,float(sys.argv[2])) for i in range(4)]),[])
    r.sort(key=lambda a:-a[0]); pickle.dump(r,open('/srv/pw/s/res%d.p'%s0,'wb'))
    for s,v in r[:9]: o=sc(v)[1]; print(round(s),[round(float(x),4 if i==5 else 2) for i,x in enumerate(v)],o[:,3].tolist(),o[:,2].tolist())
