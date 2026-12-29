from dl3 import *; import glob
A=[]
for f in glob.glob('d6_*.p'): A+=[a for a in pickle.load(open(f,'rb')) if a[1]>=3940]
u={}
for a in A: u.setdefault((ST[a[2]][1],round(a[3][0],4)),[]).append(a)
for k in sorted(u): print(k,len(u[k]),'yaw %.4f-%.4f pit %.4f-%.4f'%(min(a[3][2] for a in u[k]),max(a[3][2] for a in u[k]),min(a[3][3] for a in u[k]),max(a[3][3] for a in u[k])))
# local density maps at cp=0: m grid x yaw/pitch lattice around the two best clusters
i4=ST.index((3,4.8)); J=[];K=[]
for m in np.arange(3.5214,3.5228,.0002):
    E=eye(m,0); D=math.atan2(DG[1][0]-E[0],DG[1][2]-E[2])
    for y in np.arange(.100,.114,.001):
        for p in np.arange(.0236,.0262,.0004): J.append(photo(1,i4,[m,0,D+y,p])); K.append((round(m,5),round(y,4),round(p,4)))
r=prun(J,n=4); d={}
for k,z in zip(K,r): d.setdefault(k[0],[]).append(z['score'])
for m in d: print(m,len(d[m]),{s:d[m].count(s) for s in sorted(set(d[m]),reverse=True)[:5]})
b=[(k,z['clr'][0],z['tot'][0]) for k,z in zip(K,r) if z['score']>=3940]; print(b[:20])
