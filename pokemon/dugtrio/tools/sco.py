import sys; from dg import *; import collections
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,'rb')) if r[4]]
q=prun([r[4] for r in R]); 
for r,x in zip(R,q): r[2].append(x)
print(len(R),sorted(collections.Counter(x['score'] for x in q).items()))
o=sorted(zip(q,range(len(R))),key=lambda z:-z[0]['score'])
for x,i in o[:10]:
    r=R[i]; l=[a for a in r[2] if isinstance(a,tuple) and a[0]==171][0]; print(x['score'],x['same'],'cand',r[0],'yaw/pit',l[1:3],x['clr'][:5],x['tot'][:5],l[6])
pickle.dump([(q[i],R[i]) for _,i in o[:40]],open('/tmp/w/real_best.p','wb'))
