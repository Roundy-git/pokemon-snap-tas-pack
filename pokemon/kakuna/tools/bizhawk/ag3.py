from ag2 import *
I={}
for f in ('w0.p','w1.p','v2.p'):
    for o in pickle.load(open(f,'rb')): I[str(o[0])]=o[2][-1]
ks=['0.75/0.97/178','0.76/0.97/178','0.77/0.97/178','0.78/0.98/178']; J=[(k,float(y),float(p)) for k in ks for y in np.arange(1.702,1.7096,.0005) for p in np.arange(.364,.386,.001)]
r=prun([aimed(I[k],y,p) for k,y,p in J]); R=sorted([(a['score'],a['same'],a['clr'][:4],j) for j,a in zip(J,r)],reverse=True); pickle.dump(R,open('o3.p','wb'))
from collections import Counter
for k in ks: print(k,sorted(Counter(x[0] for x in R if x[3][0]==k).items(),reverse=True)[:9])
for x in R[:8]: print(x[:3],x[3][0],round(x[3][1],4),round(x[3][2],4))
