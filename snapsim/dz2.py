from dz import *
for i in range(5):
    b=open(f'/srv/bz/w/gr1/{i}.ram','rb').read(); s=extract(b); f,own,bef,ter=run(s); F,O,B=truth(b,s)
    for nm,X,Y in (('own',O[0],own[0]),('ter',B[0],bef[0])):
        z=D[Y>>2].astype(float); gx=np.gradient(z,axis=1); gy=np.gradient(z,axis=0); d=D[X>>2]-D[Y>>2]; A=(X!=0xfffc)&(Y!=0xfffc)&(abs(d)<150)&(abs(gx)<300)&(abs(gy)<300)
        if A.sum()<50: continue
        G=np.c_[np.ones(A.sum()),gx[A],gy[A],(z[A]-262144)/1e4]; c,_,_,_=np.linalg.lstsq(G,d[A],rcond=None); r=d[A]-G@c; print(i,nm,c.round(3),'resid',np.percentile(abs(r),[50,90]).round(1),'before',np.percentile(abs(d[A]),[50,90]))
