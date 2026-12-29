from s3 import *
for f in sorted(glob.glob('pool2/*.p'),reverse=True)[:12]:
    n=f.split('_')[1]; o=pickle.load(open(f,'rb')); w=wb(open('st/w_%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,o[1],o[2],o[3]); g=geo(z); ay,ap=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; b=val(z,ay,ap,True); e=z.c.eye
    print(f,b[0],'aim off',round(b[1]-ay,3),round(b[2]-ap,3),g,P(z),round(e[1]),[(round(math.hypot(v.x-e[0],v.z-e[2])),round(v.at,1),round(math.atan2(v.x-e[0],v.z-e[2]),2),round(v.yaw,2)) for v in z.v])
