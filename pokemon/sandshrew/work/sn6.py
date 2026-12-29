import sys; sys.argv=['x','.3']
exec(open('sn4.py').read().split("if __name__")[0])
for lat in (1.0,):
    a,J,n=spot(.27081,lat,'f'); print('J',J)
    for yaw in (-.6,-.3,0,.3):
        for pt in (.1,.2,.3,.4,.5):
            c=cpy(a); c.pitch=pt; c.yaw=yaw; co.step(c,0,0,0); w=world(c); o=(C.c_int*30000)(); k=VL.hitscan(co.c,C.byref(w),0xA2,2,o,10000); H=np.array(o[:3*min(k,10000)]).reshape(-1,3)
            if k: print(yaw,pt,k,'rx',H[:,0].min(),H[:,0].max(),'ry',np.percentile(H[:,1],(0,10,50,90,100)),'t',H[:,2].min(),H[:,2].max(),'di',c.di,'eye-at',[round(p-q,1) for p,q in zip(c.at,c.eye)],'thr',c.thr)
