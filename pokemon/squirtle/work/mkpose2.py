import sys; from sq import *; import lib; from lib import *; from lib import _load
A={6:[float(k) for k in range(0,41,2)],7:[0.,5.,10.,15.,20.,25.,29.],8:[float(k) for k in range(0,53,3)]}
L=[(7,a,t) for a in A for t in A[a]]; L=[q for q in L if _load(key(*q)) is None]; print(len(L)); t0=time.time(); poses(L[:int(sys.argv[1])],'valley'); print(time.time()-t0)
