from rsc import *; import time
from multiprocessing import Pool
def f(j): lo,hi,s,it=j; L.setmind(104.); v,x,q=anneal(0,63,lo,hi,it,s); return v,x,q,lo
if __name__=='__main__':
    t=time.time(); it=int(sys.argv[1]); n=int(sys.argv[2]); W=[tuple(int(PR.searchsorted(float(v))) for v in a.split('-')) for a in sys.argv[4:]]
    R=Pool(4).map(f,[(l,h,s+100,it) for l,h in W for s in range(n)],chunksize=1); print('%.0fs'%(time.time()-t))
    for l,h in W:
        Z=sorted([r for r in R if r[3]==l],key=lambda r:-r[0]); print('p%.3f-%.3f'%(PR[l],PR[h]),[round(z[1]) for z in Z[:8]]); print(show(Z[0][2]))
    pickle.dump(R,open(sys.argv[3],'wb'))
