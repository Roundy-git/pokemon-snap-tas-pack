from sl import *
import random,collections; seed=int(sys.argv[1]); random.seed(seed); N=int(sys.argv[2]); X0,X1,T,PX0,PX1,PY0,PY1=eval(sys.argv[3])
M=[(random.uniform(X0,X1),random.choice(T),random.uniform(PX0,PX1),random.uniform(PY0,PY1)) for _ in range(N)]
P=[mk(at_x(m[0]),None,*m[1:]) for m in M]; r=prun(P); pickle.dump((M,r,P),open(f'/tmp/w/lo_{seed}.p','wb'))
R=sorted(((S(a),tuple(round(v,2) for v in m)) for m,a in zip(M,r)),key=lambda q:-q[0][0])
print(sorted(collections.Counter(s[0] for s,m in R).items(),reverse=True)[:8]); print(*R[:10],sep='\n')
for j,n,b in((0,'x',5),(1,'t',.2),(2,'px',3),(3,'py',.5)):
    B=collections.defaultdict(list)
    for s,m in R: B[round(m[j]//b*b,1)].append(s[0])
    print(n,[(k,len(v),max(v),sum(q>=4060 for q in v),sum(q>=4080 for q in v)) for k,v in sorted(B.items())])
