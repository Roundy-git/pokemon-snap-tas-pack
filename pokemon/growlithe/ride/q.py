from op import *
for s in ():
    z=pickle_load(s)[1]; print(s,z.m,z.di,z.turn,z.dir,z.thr,z.yaw,np.array(z.at[:])-z.eye[:],z.cp)
z=pickle_load(sys.argv[1])[1]
for i in (0,): 
  with mp.Pool(4) as P:
    for o in P.starmap(cand,[(bytes(z),i,k,3,12) for k in range(4)]): print([(q[1],q[3],q[4]) for q in o])
