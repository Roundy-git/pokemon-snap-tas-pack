from real import *
t=time.time(); K=[(121,a,round(.8*i,3)) for a in(0,1) for i in list(range(0,26))+list(range(90,101))]; poses(K,5); print('ok',len(K),time.time()-t)
