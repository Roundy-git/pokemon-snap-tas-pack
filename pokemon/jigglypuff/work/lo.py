import sys,pickle; sys.path.insert(0,'/srv/jp'); from jrd import rows
import numpy as np
D={}
for n,T,e,p,lat,b,M in rows('/srv/jp/long.csv'):
    if n<4735: continue
    bl=[1000,0,6000] if b==0x800f5a94 else [0,0,0]
    for m in M:
        if m['id']==39 and m['o'][-4:] in('ee10','72c8','9240'): 
            D.setdefault(m['o'][-4:],{})[T]=(m['x']-bl[0],m['y'],m['z']-bl[2],m['yaw'],m['at'],m['an'][-5:])
S={}
for k,o,z,an in(('s','ee10',3358,'8f850'),('5','72c8',3521,'89bc0'),('6','9240',3770,'89bc0')):
    d=D[o]; S[k]=[(t-z,*d[t][:5]) for t in sorted(d) if d[t][5]==an and t>=z]; a=np.array(S[k]); print(k,len(a),a[0],a[-1],'gaps',np.unique(np.diff(a[:,0]),return_counts=True))
pickle.dump(S,open('/srv/jp/long.p','wb'))
