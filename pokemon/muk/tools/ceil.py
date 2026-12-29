from ms import *; import time; from multiprocessing import Pool
def f(j): a,use,lo,hi,s=j; v,x,q=anneal(a,use,fidx(lo),fidx(hi),4000,s); return x,v,j,q
if __name__=='__main__':
    t=time.time(); f((2,15,1.0,2.0,1)); print('one',time.time()-t,flush=True)
    J=[(a,15,lo,lo+.25,s) for a in range(4) for lo in np.arange(.5,2.25,.25) for s in range(3)]
    with Pool(4) as p: R=p.map(f,J,chunksize=1)
    pickle.dump(R,open('ceil.p','wb')); print(time.time()-t)
    B={}
    for x,v,j,q in R:
        k=(j[0],float(j[2])); 
        if k not in B or x>B[k][0]: B[k]=(x,q)
    for k in sorted(B): 
        x,q=B[k]; w=score(k[0],q)[2]; print(k,x,'p%.3f'%RK[int(q[0])],w[:,3].tolist(),w[:,2].tolist())
