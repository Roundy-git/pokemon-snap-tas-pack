import sys,pickle; sys.argv=[sys.argv[0]]+sys.argv[1:]
import sv,numpy as np
from S import r0,r1,q
def pos(Q,l): a=[np.interp(Q,q,c) for c in (r0[0],r0[1],r1[0],r1[1])]; return a[0]+(a[2]-a[0])*l,a[1]+(a[3]-a[1])*l
L,S=pickle.load(open(sys.argv[1],'rb'))
for T,c,m in S:
    if T not in (1532,1534,1536,1538): continue
    x,z=pos(c['p'],c['lat']); print(T,'rail check',round(x-c['eye'][0],1),round(z-c['eye'][2],1),'yaws',[round(a[5],2) for a in m],'M',[round(v) for v in m[0][2:5]])
    for l in (.40,.46,.52): 
        r=[]
        for Q in np.arange(.384,.413,.003):
            X,Z=pos(Q,l)
            try: b=sv.opt((X,c['eye'][1],Z),m,y=1.78,p=.5,w=.16,n=3)
            except ValueError: b=(0,0,0,[])
            r.append((round(Q,3),round(b[0]),round(b[1],2),round(b[2],2)))
        print('  lat',l,[a[:2] for a in r],max(r,key=lambda a:a[1]))
