import sys
from fin import *
k=int(sys.argv[1]); J=[(yw,xz,A,lo) for yw in(-.35,-.15) for xz in((-253.5,2920),(-240,2905)) for lo in(1.335,1.348) for A in(5,20)]
for yw,xz,A,lo in J[k::3]:
    P=[(868,-192,.75,5),(829,1468,5.2,5),(*xz,yw,0)]; x,j,q=h((P,A,lo,lo+.012,1)); print(yw,xz,A,lo,x,'p%.3f'%RK[int(q[0])],eye(q).round(),score(2,q)[2][:,3],flush=True)
