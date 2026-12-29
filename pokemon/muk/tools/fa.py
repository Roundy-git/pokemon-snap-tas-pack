from fin import *
if __name__=='__main__':
    P=[(763,-535,3.33,5),(857,1409,4.2,5),(-252,2939,.12,0)]
    J=[(P,a,lo,lo+.012,1) for lo in(1.345,1.357,1.369) for a in(80,5)]
    with Pool(1) as p:
        for x,j,q in p.imap(h,J): print(j[2],j[1],x,'p%.3f'%RK[int(q[0])],eye(q).round(),score(2,q)[2][:,3],flush=True)
