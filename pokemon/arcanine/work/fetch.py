from ab import *
t=time.time(); L=[(59,a,float(x)) for a in (6,0,1,2,3,4,5) for x in range(0,LEN[a]+1,STEP[a])]
k=int(sys.argv[1]); P=poses(L[k:k+120],'volcano'); print(len(L),len(P),sum(p is not None for p in P),round(time.time()-t))
