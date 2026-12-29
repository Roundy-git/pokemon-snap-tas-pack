from real import *; import glob
N=int(sys.argv[1]) if len(sys.argv)>1 else 6
for f in sorted(glob.glob('pool/*.p'),key=lambda f:int(os.path.basename(f).split('_')[0]))[:N]:
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,r[1],r[2],r[3]); b=pic(z); g=geo(z)
    print(f[5:],len(r[1]),r[2],r[3],P(z),z.nrand,g,[(round(math.hypot(v.x-z.c.eye[0],v.z-z.c.eye[2])),round(v.at,1),round(math.atan2(v.x-z.c.eye[0],v.z-z.c.eye[2]),2)) for v in z.v],round(z.c.eye[1]),[round(float(q),2) for q in b],flush=True)
