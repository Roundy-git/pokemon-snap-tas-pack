from g import *
import numpy as np
e=Biz('ey'); 
for _ in range(20): e.step()
e.load('/srv/bz/w/vb6.State'); e.step('');
out={}; t0=time.time()
def wf(a,v): e.ev('memory.writefloat(%d,%r,true)'%(a&0x7fffff,v))
for lat in(0.,.25,.5,.75,1.):
    for p in np.arange(.0,.14,.004 if lat in(0,1) else .008):
        e.load('/srv/bz/w/vb6.State'); wf(M,float(p)); wf(M+4,lat); 
        for _ in range(3): e.step('')
        S=st(e); out[(round(float(p),4),lat)]=S
        if time.time()-t0>80: break
pickle.dump(out,open('eye.p','wb')); D=(-5569,41)
for k,S in sorted(out.items(),key=lambda z:(z[0][1],z[0][0])): print(k,round(S['p'],4),round(S['lat'],3),S['T'],[round(x) for x in S['eye']],round(math.dist((S['eye'][0],S['eye'][2]),D)))
e.close()
