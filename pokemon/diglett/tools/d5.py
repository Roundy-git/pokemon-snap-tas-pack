from dl3 import *; import time
sd=int(sys.argv[1]); rng=np.random.default_rng(sd); T0=time.time(); i4=ST.index((3,4.8)); i5=ST.index((3,5.4)); o=[]
while time.time()-T0<55:
    m=rng.uniform(3.519,3.527); E=eye(m,0); y0=math.atan2(DG[1][0]-E[0],DG[1][2]-E[2]); q=np.array([m,0,y0+rng.uniform(-.16,.16),rng.uniform(-.06,.05)]); st=int(rng.choice([i4,i5]))
    if score(1,st,q)[0]<880: continue
    c=ct.c_int(st); s=L.climb(1,ct.byref(c),D_(q),500,int(rng.integers(1<<40)),i4,i5); o.append((s,c.value,q))
o.sort(key=lambda z:-z[0]); S=[];seen={}
for s,st,q in o:
    E=eye(q[0],0); c=(st,round(q[0]/.0005),round((q[2]-math.atan2(DG[1][0]-E[0],DG[1][2]-E[2]))/.01),round(q[3]/.008)); seen[c]=seen.get(c,0)+1
    if seen[c]<=2: S.append((s,st,q))
S=S[:1200]; r=prun([photo(1,s,q) for _,s,q in S],n=1); sm=lambda z:1000*(.2+.8*(min(768,z['clr'][0])-4)/764)*z['clr'][0]/z['tot'][0]
A=[(sm(z),z['score'],x[1],x[2],z['clr'][0],z['tot'][0],x[0]) for x,z in zip(S,r)]; A.sort(key=lambda z:-z[0]); print(sd,len(o),len(S),time.time()-T0)
for a in A[:5]: print(round(a[0],1),a[1],ST[a[2]],a[3].round(5),a[4],a[5],round(a[6],1))
pickle.dump(A,open('d5_%d.p'%sd,'wb'))
