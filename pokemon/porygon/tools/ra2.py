import sys; F=sys.argv[1:]
from ra import *
for f in F:
    for T,p in pickle.load(open(f,'rb')).items():
        r=prun([p])[0]; y0,t0=ya(p)
        G=grid(p,[-.6+.03*i for i in range(9)],[.06+.03*i for i in range(6)]); b=G[0]
        G=grid(p,[b[1]+.01*i for i in(-2,-1,0,1,2)],[b[2]+.01*i for i in(-2,-1,0,1,2)]); print(f,T,round(y0,3),round(t0,3),r['score'],r['same'],G[0],flush=True)
