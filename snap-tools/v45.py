import pickle,glob,struct,json
from oracle import *
B=[]
for f in sorted(glob.glob('/tmp/w/w[ABCD]_*.p')+glob.glob('/tmp/w/v[ABCD]_*.p')):
    for i,r in enumerate(pickle.load(open(f,'rb'))):
        if r['ph']: B.append((f,i,r))
a=prun([r['ph'][0] for f,i,r in B]); S=sorted(((s['score'],f,i) for s,(f,i,r) in zip(a,B)),reverse=True); print(len(B),S[:8])
k=[j for j,s in enumerate(a) if s['score']==4520][0]; f,i,r=B[k]; print(a[k]); print(json.dumps(r['q'])); print(r['ev'],r['fl'],r['shots'],r['pest'],r['ap'],r['hit'],len(r['ph']))
p=r['ph'][0]; print([struct.unpack('>5f',p[0x24+24*i:0x38+24*i]) for i in range(5)],struct.unpack('>6f',p[8:32]))
pickle.dump(r,open('/mnt/project-files/pokemon/meowth/run4520/run.p','wb')); json.dump(r['q'],open('/mnt/project-files/pokemon/meowth/run4520/q.json','w'))
