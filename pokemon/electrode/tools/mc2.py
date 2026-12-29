from ef import *; g=random.gauss; random.seed(4)
P=[];K=[]
for m in(.6143,.6147,.6151,.6155,.6163):
  for td,ta in((135.2,220.8),(135.2,222.4),(136.,221.6),(136.,223.2)):
    for _ in range(70): P.append(photo(m,1.,-1.4585+g(0,.002),-.028+g(0,.004),ta,td)); K.append((m,td,ta))
r=prun(P)
for k in dict.fromkeys(K):
    v=[x['score'] for x,q in zip(r,K) if q==k]; print(k,{t:round(100*sum(s>=t for s in v)/len(v)) for t in(5200,5220,5230,5240,5250)})
