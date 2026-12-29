import pickle,sys
from cdx import *
S={}
for t in ('ya','yb','yc','xa','xb','xc','z1','z2','z3'):
    R=pickle.load(open('land_%s.p'%t,'rb'))[1]; S.update({b:(o['score'],o['same']) for b,o in zip(R,prun(R,n=2))})
X=pickle.load(open('cdx.p','rb')); K={round(float(x[0][3]),5) for x in X}
X+=[(q,*v) for q,v in ((conf(b),*[v]) for b,v in S.items()) if q is not None and v[0]>4000 and round(float(q[3]),5) not in K]; pickle.dump(X,open('cal5.p','wb')); print(len(X))
def side(q):  # is the aim left or right of the small Rapidash
    E=rs2.eye(q); P=PT[0][int(q[5])]; return 'left' if q[3]>math.atan2(P[0]-E[0],P[2]-E[2]) else 'right'
G={'left':[],'right':[]}
for x in X: G[side(x[0])].append(x)
for k,m in (('left',1),('right',2)):
    print(k,len(G[k]))
    for cm in range(6,14):
        rs2.L.setcen(1,cm); hi=lo=ok=0; D=[]
        for q,sc,sa in G[k]:
            big=(sc-sa)/2>1800; s=rs2.score(m,q)[0]; sb=s>4500; ok+=sb==big; hi+=sb and not big; lo+=big and not sb
            if sb and big: D.append(sc-s)
        print('  limit',cm,'right',ok,'wrongly big',hi,'missed',lo,'real-sim',np.percentile(D,[10,50,90]).round() if D else '')
