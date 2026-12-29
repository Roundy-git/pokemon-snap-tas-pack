from aim import *; import pickle
# dense map of the aims for one real photo record: broad sample, then around the best
src,T,seed,secs,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
L=pickle.load(open(src,'rb')); rec=[l[2][-1] for l in L if l[2][7]==T][0]; rng=np.random.default_rng(seed); t=time.time(); A=[]
while time.time()-t<secs:
    J=[]
    B=sorted(A,key=lambda a:-a[0])[:25]
    for i in range(170):
        if not B or rng.random()<(.5 if time.time()-t<secs*.6 else .1): q=(rng.uniform(2.80,2.91),rng.uniform(-.192,-.176))
        else: b=B[int(rng.integers(len(B)))]; q=(b[1]+rng.normal()*.0008,b[2]+rng.normal()*.0006)
        J.append(q)
    for q,z in zip(J,prun([reaim(rec,*q) for q in J],n=1)): A.append((z['score'],*q,[c for c,u in zip(z['clr'],z['tot']) if u>0],[u for u in z['tot'] if u>0]))
pickle.dump((rec,A),open(out,'wb')); A.sort(key=lambda a:-a[0]); print(T,len(A),[(a[0],round(a[1],4),round(a[2],4),a[3],a[4]) for a in A[:4]])
import collections; print(sorted(collections.Counter(a[0] for a in A).items())[-6:])
# robustness: mean score of neighbours
M=np.array([a[:3] for a in A]); r=[]
for a in A[:60]:
    d=np.hypot((M[:,1]-a[1])/.0006,(M[:,2]-a[2])/.0005)<1; r.append((M[d,0].mean(),d.sum(),a[0],round(a[1],4),round(a[2],4)))
print(sorted([x for x in r if x[1]>5],key=lambda x:-x[0])[:4])
