from z5 import *
import numpy as np
f=sorted(glob.glob('pool4/*.p'),reverse=True)
o=pickle.load(open(glob.glob('best/06170*')[0],'rb')); w=wb(open('st/w_c00.wb','rb').read()); w.nrand=0; B=[steps(w,o[1],o[2],o[3])[1],ld(f[0])]
for z in B:
    M=scene(z); e=tuple(a-b_ for a,b_ in zip(z.c.eye,z.c.vel)); b=val(z,AL.geo(C.byref(z),(fl*3)()) and C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value,True); y,p=b[1],b[2]; print('aim',y,p,b[0],'eye',e)
    for i in range(3):
        a=math.atan2(M[i]['pos'][0]-e[0],M[i]['pos'][2]-e[2]); out=[]
        s,m=compose('cave',z.c.blk,[M[i]],e); 
        for q in (y,a): r=fast(s,e,at_of(e,q,p),m); out.append(('alone',round(q-a,2),r.clr[0],r.tot[0]))
        for j in range(3):
            if j!=i: s,m=compose('cave',z.c.blk,[M[i],M[j]],e); r=fast(s,e,at_of(e,a,p),m); out.append(('with',j,r.clr[0],r.tot[0]))
        print(i,out)
