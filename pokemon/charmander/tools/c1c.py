from rsc import *; import time
from multiprocessing import Pool
def f(j): use,s,lo,hi,it,md=j; L.setmind(float(md)); v,x,q=anneal(0,use,lo,hi,it,s); return v,x,lo,use,q,md
if __name__=='__main__':
    t=time.time(); B=np.arange(0,len(PR)-1,19); it=int(sys.argv[1]); n=int(sys.argv[2])
    J=[(63,s,int(b),int(min(b+18,len(PR)-1)),it,104) for b in B for s in range(n)]
    R=Pool(4).map(f,J,chunksize=1); print('%.0fs'%(time.time()-t),len(J))
    for b in B:
        Z=sorted([r for r in R if r[2]==b],key=lambda r:-r[0]); print('p%.2f'%PR[b],[round(z[0]) for z in Z[:6]],'cart',PR[int(Z[0][4][0])].round(3))
    Z=sorted(R,key=lambda r:-r[0]); print(show(Z[0][4])); pickle.dump(R,open('c1c.p','wb'))
