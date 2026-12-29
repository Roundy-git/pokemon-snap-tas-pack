from rt2 import *
import rt2
def stie(b,ks,D,A2,rounds=4,w=.02,n=130,seed=0,nj=2,a3=0):
    R=random.Random(seed); b=order3(b,ks); _,y,p=rec_view(b); best=[(0,(y,p,A2[0]))]
    for r in range(rounds):
        J=[]
        for k in range(n):
            q=best[k%min(6,len(best))][1]; a=R.choice(A2) if r==0 else max(A2[0],min(A2[-1],q[2]+R.choice((-1,0,0,1)))); J.append((q[0]+w*R.gauss(0,1),q[1]+.7*w*R.gauss(0,1),a))
        O=oracle.prun([mkp(b,ks,(*j,(j[2]+D) if j[2]+D<60 else 0,a3)) for j in J],n=nj); best=sorted(best+[(o['score'],j,o['clr'][:3],o['same']) for o,j in zip(O,J)],key=lambda a:-a[0])[:12]; w*=.5
    return best
if __name__=='__main__':
    f=sys.argv[1]; N,J,r,O=pickle.load(open('shots/%s.p'%f,'rb')); k=r['k3']-1; ks=(k+276,k+116,k)
    for D in eval(sys.argv[2]): print(f,k,'D',D,fmt(stie(r['b'],ks,D,list(range(38,50))),3),flush=True)
