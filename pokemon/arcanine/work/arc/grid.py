from judge import *; import struct
from multiprocessing import freeze_support
for tag in sys.argv[1:]:
    X=pickle.load(open('PH_%s.p'%tag,'rb')); seen=set()
    for p,q in X[:12]:
        c=struct.unpack('>6f',p[0][8:32]); k=round(c[0],1)
        if k in seen: continue
        seen.add(k); e=c[:3]; y=math.atan2(c[3]-e[0],c[5]-e[2]); pt=math.atan2(c[4]-e[1],math.hypot(c[3]-e[0],c[5]-e[2])); D=[(a*.005,b*.005) for a in range(-7,8) for b in range(-6,7)]; R=[]
        for a,b in D: r=bytearray(p[0]); r[20:32]=struct.pack('>3f',*at_of(e,y+a,pt+b)); R.append(bytes(r))
        Q=prun(R,n=4); o=sorted(range(len(D)),key=lambda i:-Q[i]['score']); print(tag,'moment',k,'photo',q['score'],'best aims',[(Q[i]['score'],Q[i].get('same'),D[i]) for i in o[:5]], 'yaw,pitch',round(y,4),round(pt,4))
        pickle.dump((y,pt,[(Q[i]['score'],Q[i].get('same'),*D[i]) for i in range(len(D))]),open('grid_%s_%s.p'%(tag,k),'wb'))
