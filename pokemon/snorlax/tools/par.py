from sl import *; import random,collections
random.seed(int(sys.argv[1])); t0=time.time(); ph=[];M=[]
# 24.8 / 25.2, right and left framings
for _ in range(4600):
    t=random.choice([24.8,25.2]); rt=random.random()<.7
    m=(random.uniform(340,372),t,random.uniform(41.5,45.5) if rt else random.uniform(18.5,22.5),random.uniform(38.6,41.2)); ph.append(mk(at_x(m[0]),None,*m[1:])); M.append(m)
r=prun(ph); pickle.dump((M,r),open(f'/tmp/w/par_{sys.argv[1]}.p','wb'))
for t in(24.8,25.2):
    v=[(a['clr'][2]/a['tot'][2] if a['clr'][2]>=768 else 0,a['score'],m,a['clr'][2],a['tot'][2]) for m,a in zip(M,r) if m[1]==t]; print(t,sorted(collections.Counter(q[1] for q in v).items(),reverse=True)[:4],sorted(v,reverse=True)[:3])
print(time.time()-t0)
