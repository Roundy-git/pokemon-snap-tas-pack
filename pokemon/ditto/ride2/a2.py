from aim import *
tag=sys.argv[1]; back=int(open('st/back_%s'%tag).read()); secs=float(sys.argv[2]); w=wb(open('st/w_%s.wb'%tag,'rb').read()); w.nrand=0
at,e=w.c.at,w.c.eye; print('view',math.atan2(at[0]-e[0],at[2]-e[2]),dsc(w))
with mp.Pool(4) as P_: R=P_.map(jb,[(bytes(w),back,s,secs) for s in range(int(sys.argv[3]) if len(sys.argv)>3 else 8)],1)
for (B,b0) in R: print(round(B[0]),B[1],b0[:3])
pickle.dump((back,R),open('aim_%s.p'%tag,'wb'))
