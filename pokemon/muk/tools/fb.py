from fin import *
A=int(sys.argv[1]); 
P=[(831,-522,2.26,5),(829,1469,5.21,5),(-252,2939,.12,0)]
for lo in(1.357,1.367,1.377,1.387,1.397):
    x,j,q=h((P,A,lo,lo+.01,1)); print(A,lo,x,'p%.3f'%RK[int(q[0])],q[:5].round(3),eye(q).round(),score(2,q)[2][:,3],flush=True)
