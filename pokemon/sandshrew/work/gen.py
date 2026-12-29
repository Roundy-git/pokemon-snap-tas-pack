from ev import *
L=[(27,8,t/2) for t in range(50,73)]+[(27,7,t*1.) for t in range(0,65)]+[(27,2,t*1.) for t in range(0,33)]+[(27,3,t/1.) for t in range(0,51)]+[(27,0,t*2.) for t in range(20)]
t0=time.time()
for i in range(0,len(L),40): lib.poses(L[i:i+40],'valley'); print(i,time.time()-t0,flush=True)
