from ver import *
R=pickle.load(open('c1.p','rb')); R.sort(key=lambda r:-r[0]); S=R[:60]; O=prun([rec(r[4],r[2]) for r in S],n=4)
for tl in (0,1):
    L.settl(tl); d=[];e=[]
    for r,o in zip(S,O):
        w=score(r[2],r[4])[2]; idx=[r[2]]+[j for j in range(5) if j!=r[2] and r[4][8+4*j]>=0]
        x=score(r[2],r[4])[1]; e.append(x-o['score'])
        for k,i in enumerate(idx): d.append((w[i][3]-o['clr'][k],w[i][2]-o['px'][k],o['clr'][k]))
    d=np.array(d); e=np.array(e); print(tl,'clr err',d[:,0].mean(),d[:,0].std(),'px',d[:,1].mean(),d[:,1].std(),'score err med',np.median(e),np.percentile(e,[10,90]))
