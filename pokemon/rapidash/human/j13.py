# ceiling of the one-bounce layout: no noise, aim must hold +-W
import sys
A=list(sys.argv); W0=float(A[2]); sys.argv=['j12','1','0',A[3]]
import j12; from j12 import *
j12.W=W0; Z=np.zeros(8)
def go(seed):
    rs2.L.setshp(0.); rs2.L.setmind(0.); rng=np.random.RandomState(seed); P=[]; T=time.time()
    while time.time()-T<55:
        if len(P)<50 or rng.rand()<.12: sb=rng.randint(292,304); a=(rng.randint(242,258),sb,sb-rng.randint(1,6),rng.randint(55,60),rng.uniform(1.18,1.25),rng.uniform(-.1,.6),rng.randint(10,20))
        else:
            c=P[min(len(P)-1,int(rng.exponential(5)))][1]; a=(c[0]+rng.randint(-1,2),c[1]+rng.randint(-1,2),0,max(55,c[3]+rng.randint(-1,2)),c[4]+.006*rng.randn(),c[5]+.07*rng.randn(),max(10,c[6]+rng.randint(-1,2))); a=(a[0],a[1],a[1]-min(6,max(1,c[1]-c[2]+rng.randint(-1,2))))+a[3:]
        P.append((one(a+(Z,)),a)); P.sort(key=lambda t:-t[0]); P=P[:60]
    return P[:8]
if __name__=='__main__':
    with Pool(4) as Q: P=sorted(sum(Q.map(go,range(4)),[]),key=lambda t:-t[0])
    j12.FULL=1
    for s,a in P[:9]: print(one(a+(Z,)),round(s),a[:4],'p%.4f la%.2f'%a[4:6],a[6])

