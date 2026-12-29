from dl3 import *; import time,glob
T0=time.time(); sd=int(sys.argv[1]); SEC=float(sys.argv[2]); rng=np.random.default_rng(sd); i4=ST.index((3,4.8)); i5=ST.index((3,5.4)); sm=lambda z:1000*(.2+.8*(min(768,z['clr'][0])-4)/764)*z['clr'][0]/max(1,z['tot'][0])
A=[]
for f in glob.glob('d5_*.p')+glob.glob('d6_*.p'): A+=[tuple(a[:6]) for a in pickle.load(open(f,'rb'))]
key=lambda a:-(a[0]+(4 if a[1]>=3940 else 0)+(20 if a[1]>=3960 else 0)); n=0
def nich(A,per,cap):
    A.sort(key=key); S=[];seen={}
    for a in A:
        E=eye(a[3][0],0); c=(a[2],round(a[3][0]/.0004),round(a[3][2]/.012),round(a[3][3]/.008)); seen[c]=seen.get(c,0)+1
        if seen[c]<=per: S.append(a)
    return S[:cap]
while time.time()-T0<SEC:
    A=nich(A,3,150); J=[]; C=[]
    for _ in range(6000):
        p=A[min(len(A)-1,int(rng.exponential(40)))]; k=10**(-2*rng.random()); q=p[3]+rng.normal(0,1,4)*[.0006*k,0,.012*k,.012*k]; q[1]=0 if rng.random()<.6 else abs(rng.normal(0,.006*k)); st=p[2] if rng.random()<.95 else (i4 if p[2]==i5 else i5)
        if rng.random()<.6: a,b=eye(q[0],0),eye(p[3][0],0); q[2]+=math.atan2(DG[1][0]-a[0],DG[1][2]-a[2])-math.atan2(DG[1][0]-b[0],DG[1][2]-b[2])
        C.append((score(1,st,q)[0]+rng.normal(0,1.5),st,q))
    C.sort(key=lambda z:-z[0]); J=[(s,q) for _,s,q in C[:900]]
    r=prun([photo(1,s,q) for s,q in J],n=1); n+=len(J); A+=[(sm(z),z['score'],s,q,z['clr'][0],z['tot'][0]) for (s,q),z in zip(J,r)]
A.sort(key=key); print(sd,n,round(time.time()-T0),'n3940',sum(a[1]>=3940 for a in A))
for a in A[:4]: print(round(a[0],1),a[1],ST[a[2]],a[3].round(5),a[4],a[5])
pickle.dump(A,open('d6_%d.p'%sd,'wb'))
