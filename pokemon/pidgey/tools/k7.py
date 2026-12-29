from ks import *
from multiprocessing import Pool
T=[(673,726,889,-1017),(700,727,889,-1029)]
def f(a):
    K,t,s=a; C,P=opt(K,T[t],s,1500); return K,t,round(C,1),[round(x,1) for x in ev(P,T[t],True)[1:4]],P
if __name__=='__main__':
    with Pool(3) as p: R=p.map(f,[(K,t,s) for K in (4,5,6,7,8) for t in (0,1) for s in (1,2)],chunksize=1)
    for r in sorted(R,key=lambda r:(r[0],r[2])): print(r)
