import math
import sys; sys.path.insert(0,'/tmp/w'); from base0 import *
for t in sys.argv[1:]:
    O=pickle.load(open('/tmp/w/bz/%s.p'%t,'rb')); I=[o for o in O if o['ph']]; R=prun([o['ph'][-1] for o in I]) if I else []
    for o in O:
        if not o['ph']: print(t,'none',o['p'],o['L'][-1]); continue
        x=R[I.index(o)]; p=o['ph'][-1]; k=sorted((struct.unpack('>I',p[0x20+24*j:0x24+24*j])[0]>>19,round(getpk(p,j)[0],1),round(getpk(p,j)[1])) for j in range(5)); E=struct.unpack('>3f',p[8:20]); A=struct.unpack('>3f',p[20:32])
        print(t,x['score'],x['same'],{a:b for a,b in o['p'].items()},'aimerr',o['at'],[z for z in k if z[0]==101],'eye',[round(v,1) for v in E],'yaw',round(math.atan2(A[0]-E[0],A[2]-E[2]),5),'pit',round(math.asin((A[1]-E[1])/20),4),'mxstick',max(max(abs(l[6]),abs(l[7])) for l in o['L']),x['clr'][:4],x['tot'][:4])
