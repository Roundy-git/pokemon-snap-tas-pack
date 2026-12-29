import sys
from fin import *
k=int(sys.argv[1]); C=dict(A=(-176,2941,5.75),B=(-310,2903,5.97),C=(-209,2943,5.97),D=(-153,2950,6.04),E=(-192,2952,5.84),F=(-169,2942,5.91),G=(-153,2938,5.87),H=(-251,2963,5.85))
J=[(n,A,lo) for lo in(1.338,1.35) for n in C for A in(20,40)]
for n,A,lo in J[k::3]:
    P=[(868,-192,.75,5),(829,1460,5.1,5),(*C[n],0)]; x,j,q=h((P,A,lo,lo+.014,2)); print(n,A,lo,x,'p%.3f'%RK[int(q[0])],eye(q).round(),score(2,q)[2][:,3],flush=True)
