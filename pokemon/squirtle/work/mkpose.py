import sys; from sq import *; import lib; from lib import *; from lib import _load
A={9:[k/2 for k in range(0,81)],10:[float(k) for k in range(0,44,2)],4:[float(k) for k in range(16)],5:[float(k) for k in range(0,60,2)],0:[float(k) for k in range(0,30,3)],3:[float(k) for k in range(0,30,2)]}
L=[(7,a,t) for a in A for t in A[a]]; L=[q for q in L if _load(key(*q)) is None]; print(len(L)); t0=time.time(); poses(L[:int(sys.argv[1])],'valley'); print(time.time()-t0)
