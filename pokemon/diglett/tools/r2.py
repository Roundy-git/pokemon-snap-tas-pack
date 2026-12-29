from r1 import *
R={5449:(2.1380,2.1412),5448:(2.1405,2.1435)}
J=[];K=[]
for X,(a,b) in R.items():
    p=pickle.load(open('/srv/bz/nA20_%d.pk'%X,'rb'))[2][-1][5]
    for t in np.arange(.02445,.0251,.00004):
        for y in np.arange(a,b,.00005): J.append(aim(p,y,t)); K.append((X,round(t,5),y))
r=prun(J,n=4); print(len(J)); M={}
for k,z in zip(K,r): M.setdefault(k[:2],[]).append((z['score']-3860)//20)
for k in sorted(M): print(k,''.join('#' if v>=4 else '3' if v==3 else '2' if v==2 else '.' for v in M[k]))
