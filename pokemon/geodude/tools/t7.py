from ge import *; import glob
O=np.concatenate([pickle.load(open(f,'rb')) for f in glob.glob('/tmp/w/t8_*.p')]); O=O[np.argsort(-O[:,8])][:600]
P=[photo(1,r) for r in O]; S=prun(P); c=np.array([x['clr'][1] for x in S]); sc=np.array([x['score'] for x in S]); print(np.bincount(c)[245:],sc.max(),(sc==sc.max()).sum())
i=np.argsort(-(sc*1000+c))[:40]; pickle.dump([(O[j],S[j]) for j in i],open('/tmp/w/t9.p','wb'))
for j in i[:8]: print([round(float(x),5) for x in O[j][:7]],O[j][7:11],S[j]['score'],S[j]['same'],S[j]['clr'][:2],S[j]['px'][:2],S[j]['tot'][:2],S[j]['wide'][:2])
