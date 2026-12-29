from ev import *
L=[(27,3,t*1.) for t in range(1,46)]
t0=time.time()
for i in range(0,len(L),12):
    try: lib.poses(L[i:i+12],'valley'); print(i,time.time()-t0,flush=True)
    except Exception as e: print(i,'fail',repr(e)[:100],flush=True)
