from ks import *; from oracle import *
r=np.random.default_rng(3); P=[]
def sm():
    u=r.random(); return 0. if u<.5 else 400. if u<.7 else r.uniform(0,400)
best=[1.6812,1.0,1.7055,.3225,178]; n=450
for good in(1,0):
    for _ in range(n):
        s=[sm() for _ in range(6)]
        if good: s=[0,sm(),0,0,400,sm()]
        P.append(photo(3,[best[0]+r.normal(0,.0006),1.0,best[2]+r.normal(0,.002),best[3]+r.normal(0,.002),178]+s))
S=np.array([a['score'] for a in prun(P,n=3)]).reshape(2,-1)
for k,s in zip(('good drops','random drops'),S): print(k,'median',np.median(s),'best',s.max(),{t:round(100*float((s>=t).mean()),1) for t in(4500,4570,4600,4610,4620,4650,4700)})
