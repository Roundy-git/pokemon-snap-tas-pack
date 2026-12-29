from sr2 import *
import sys
for f in sys.argv[1:]:
    n='_'.join(os.path.basename(f).split('_')[1:3]); o=pickle.load(open(f,'rb')); w=wb(open('sp/%s.wb'%n,'rb').read()); w.nrand=0; L,z=steps(w,o[1],o[2],o[3]); print(f,'start',dsc(w)); print(o[1:4],'steps',len(L),'cart',P(w),P(z),'rand',z.nrand,'geo',geo(z)); print(dsc(z)); e=z.c.eye; print([(round(math.hypot(v.x-e[0],v.z-e[2])),round(math.atan2(v.x-e[0],v.z-e[2]),2),round((v.yaw-math.atan2(v.x-e[0],v.z-e[2]))%6.283,2),round(v.at,1)) for v in z.v])
