from oracle import *; import collections
R=[r for f in sys.argv[1:] for r in pickle.load(open(f,'rb')) if r[2]]; q=prun([r[2] for r in R]); print(len(R),sorted(collections.Counter(x['score'] for x in q).items()))
o=sorted(range(len(R)),key=lambda i:-q[i]['score'])
for i in o[:8]: print(q[i]['score'],q[i]['same'],q[i]['clr'][:4],q[i]['tot'][:4],[round(z,4) for z in R[i][1][0]],[round(z,6) for z in R[i][1][1]])
pickle.dump([(q[i],R[i]) for i in o[:20]],open('/tmp/w/loc_best.p','wb'))
