# rail lines from the game's path data for block 1,2 (exact lines, fix=1)
import sys,os,pickle,math; sys.path[:0]=['/tmp/sh/snap','/tmp/cl']; os.environ['SNAP_RAM']='/tmp/sh/ram4.bin'; os.chdir('/tmp/sh/snap')
from sprall import *
R=[]
qs=np.arange(4.0,4.995,.0025); L=[]
for q in qs:
    b=int(q); r=[]
    for j in (1,2):
        p=B[b]; g=W(W(p+4)); ma=W(g+0x18); qq=W(ma+4*j); D=W(qq+4); w0=[F(W(p+4)+4+4*i)*100 for i in range(3)]; K=pmap(qq); m=(q-b)*100; v=float(np.interp(m,[k[0] for k in K],[k[1] for k in K])); e=ev(D,v,1); r+=[e[0]+w0[0],e[2]+w0[2]]
    L.append(r)
L=np.array(L); pickle.dump((qs[0],.0025,L),open('/tmp/sh/s/rail4.p','wb'))

import importlib.util as iu; _s=iu.spec_from_file_location('clp','/tmp/cl/path.py'); clp=iu.module_from_spec(_s); _s.loader.exec_module(clp); Path=clp.Path
PT=[Path(a) for a in(0x80142974,0x80142a8c,0x8014285c)]; pickle.dump([np.array([p.at(k) for k in range(int(p.steps())+1)]) for p in PT],open('/tmp/sh/s/paths4.p','wb')); print([len(x) for x in pickle.load(open('/tmp/sh/s/paths4.p','rb'))])
