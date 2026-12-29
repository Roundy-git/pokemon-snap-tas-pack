from base import *
E=np.load('/srv/v/road1.npy'); SH=[(684.45,1529.9),(1934.2,865.9),(2661.3,601.7)]
for i,s in enumerate(SH):
    print('S%d'%(i+1),'ground',gt(*s,1))
    for lat in np.unique(E[:,4]): q=E[E[:,4]==lat]; dd=np.hypot(q[:,0]-s[0],q[:,2]-s[1]); j=dd.argmin(); print('   lat',lat,round(dd[j]),np.round(q[j],3))
# ascii map of ground type/height block1
T={}
for z in range(-300,2300,100):
    r=''
    for x in range(-600,4000,75):
        t,h=gt(x,z,1); 
        c=T.setdefault(t,chr(65+len(T)))
        for lat in(0.,1.):
            q=E[E[:,4]==lat]
            if np.hypot(q[:,0]-x,q[:,2]-z).min()<45: c='*'
        for i,s in enumerate(SH):
            if abs(s[0]-x)<38 and abs(s[1]-z)<50: c=str(i+1)
        r+=c
    print('%5d'%z,r)
print({v:hex(k&0xffffffff) for k,v in T.items()})
for z in range(-100,2000,200): print(z,[round(gh(x,z,1)) for x in range(-400,3600,250)])
