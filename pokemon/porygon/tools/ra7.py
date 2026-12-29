import sys; F=sys.argv[1:]
from ra import *
seen={}
for f in F:
    for k,v in pickle.load(open(f,'rb')).items(): seen.setdefault((k[0],k[1]),(f,k,v))
for (s,T),(f,k,v) in sorted(seen.items()):
    p=v[2]; y,t=ya(p)
    G=grid(p,[-.30+.02*i for i in range(6)],[.13+.015*i for i in range(4)]); b=G[0]
    G=grid(p,[b[1]+.007*i for i in(-1,0,1)],[b[2]+.005*i for i in(-1,0,1)]); print(s,T,round(v[1],4),G[0],flush=True)
