from real import *
f,n=sys.argv[1],sys.argv[2]; R=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0
for r in R[:4]:
    L,z=steps(w,r[1],r[2],r[3]); t=time.time(); b=pic(z); print(round(r[0]),[(round(math.hypot(v.x-z.c.eye[0],v.z-z.c.eye[2])),round(v.at,1)) for v in z.v],b[:3],b[-1],round(time.time()-t,1),flush=True)
