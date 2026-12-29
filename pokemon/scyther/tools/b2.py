from bsim import *
import time
t0=time.time(); R2=[]
for T1 in range(21,108,6):
    for up in np.arange(-60,64,1.):
        y,a,n=aim(T1,[X0,YH+148.5+CO+up,Z0]); ys,h=sim([(T1,y,a,'a')],230)
        if len(h)>1: R2.append((T1,up,h))
    if time.time()-t0>50: break
print(time.time()-t0,len(R2))
for r in R2[:60]: print(r[0],r[1],[(a,c) for a,b,c in r[2]])
