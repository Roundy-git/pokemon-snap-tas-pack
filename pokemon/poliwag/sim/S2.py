from S import *
DUR=float(sys.argv[3]) if len(sys.argv)>3 else 2.5
def job(a):
    seed,T=a; t=time.time(); out=[]; k=0
    while time.time()-t<T*.75: k+=1; out.append(run(seed*1000+k,DUR))
    out.sort(key=lambda a:-a[0]); top=out[:6]; n=0
    while time.time()-t<T:
        s,v=top[n%len(top)]; n+=1; s2,v2=run(seed*7777+n,1.5,v)
        if s2>s: top[(n-1)%len(top)]=(s2,v2)
    return top
import time
if __name__=='__main__':
    import multiprocessing as mp
    s0=int(sys.argv[1]);
    with mp.Pool(4) as p: r=sum(p.map(job,[(s0+i,float(sys.argv[2])) for i in range(4)]),[])
    r.sort(key=lambda a:-a[0]); pickle.dump(r,open('/srv/pw/s/res%d.p'%s0,'wb'))
    for s,v in r[:14]: o=sc(v)[1]; print(round(s),[round(float(x),2) for x in v],o[:,3].tolist(),o[:,2].tolist())
