# s1.py state secs rounds seed: apples from the real state after the conversions
from sr import *
def job(a): b,s,T,n,secs,R,di=a; r=anneal(wb(b),R,n,di,secs,s,T,1,0); return r
if __name__=='__main__':
    n,secs,rounds,sd=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; b=bytes(w); print(P(w),dsc(w)); t0=time.time()
    with mp.Pool(4) as p:
        R=p.map(job,[(b,sd*1000+s,300,3+s%3,secs,None,0) for s in range(4*rounds)],1); R.sort(key=lambda r:-r[0]); print([round(r[0]) for r in R],round(time.time()-t0))
        R+=p.map(job,[(b,sd*1000+500+s,60,3,secs,R[s][1],R[s][2]) for s in range(8)],1); R.sort(key=lambda r:-r[0])
    pickle.dump(R,open('s1_%s_%d.p'%(n,sd),'wb'))
    for r in R[:5]: L,z=steps(w,r[1],r[2],r[3]); print(round(r[0]),r[1],r[2],r[3],r[4],z.step,P(z),z.nrand,geo(z),dsc(z))
