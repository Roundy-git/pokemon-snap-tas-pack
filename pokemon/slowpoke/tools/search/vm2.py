from vm import *
for m in (2.686,2.70):
    xs=np.arange(5560,6400,60);zs=np.arange(-5500,-4000,75); R={}
    for ry in(1.,):
        r,E=vmap(m,0.,xs,zs,ry=ry); d=lambda x,z:math.degrees(math.atan2(x-E[0],-(z-E[2])))
        O=[(d(*k),c/max(1,p),c,p,tuple(int(v) for v in k),round(ground(*k)[0])) for k,(c,p) in r.items()]
    print(m,E.round(),'M dir',round(d(5497,-2013),1),round(math.hypot(5497-E[0],-2013-E[2])))
    for lo in range(6,20): 
        b=[o for o in O if lo<=o[0]<lo+1]
        if b: b=max(b,key=lambda o:(o[1] if o[2]>=4 else 0)); print('  dir %.1f frac %.2f clr %d of %d at %s h %d'%b)
