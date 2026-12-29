from sl import *
import random; seed=int(sys.argv[1]); random.seed(seed); N=int(sys.argv[2]); X0,X1,T0,T1,PX0,PX1,PY0,PY1=eval(sys.argv[3])
t0=time.time(); ph=[];M=[]
for _ in range(N):
    m=(random.uniform(X0,X1),round(random.uniform(T0,T1)*5)/5,random.uniform(PX0,PX1),random.uniform(PY0,PY1)); ph.append(mk(at_x(m[0]),None,*m[1:]));M.append(m)
r=prun(ph); print(len(ph),time.time()-t0); pickle.dump((M,r,ph),open(f'/tmp/w/sc4_{seed}.p','wb'))
R=sorted(((S(a),tuple(round(v,1) for v in m)) for m,a in zip(M,r)),key=lambda q:-q[0][0])
import collections; print(sorted(collections.Counter(s[0] for s,m in R).items(),reverse=True)[:6])
for q in R[:16]: print(q)
for j,n in enumerate('x t px py'.split()):
    B=collections.defaultdict(list)
    for s,m in R: B[[m[0]//10*10,m[1],m[2]//4*4,m[3]//1][j]].append(s[1]/s[3])
    print(n,[(k,round(max(v),3),round(sum(v)/len(v),3)) for k,v in sorted(B.items())])
