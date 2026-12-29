import sys
from fin import *
k=int(sys.argv[1]); P=[(762,-540,3.34,5),(829,1468,5.2,5),(-253.5,2920.4,.08,0)]; J=[(P,A,lo,lo+.008,s) for s in(2,3) for lo in(1.343,1.350,1.357) for A in(62,68,74,80)]
for j in J[k::3]:
    x,j,q=h(j); print(j[1],j[2],x,'p%.3f'%RK[int(q[0])],eye(q).round(),q[2:5].round(3),score(2,q)[2][:,3],flush=True)
