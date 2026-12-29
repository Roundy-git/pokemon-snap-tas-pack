from bsim import *
import bsim,time
# general: cart position given by a separate 'virtual' T offset: eye(T)=eyeT(T-off)
E0=bsim.eyeT
best=[]
for off in (0,40,80):
    bsim.eyeT=lambda t,off=off:E0(max(1,t-off))
    for T1 in range(4,150,3):
        for up in np.arange(-64,64,1.5):
            tgt=[X0,min(YH+148.5,YH+3.3*(T1+20))+CO+up,Z0]
            y,a,n=bsim.aim(T1,tgt); ys,h=sim([(T1,y,a,'a')],260)
            for p,q in zip(h,h[1:]): best.append((q[0]-p[0],off,T1,up,[(x[0],x[2]) for x in h]))
best.sort(key=lambda r:r[0]); print(len(best)); 
for r in best[:12]: print(r)
late=[r for r in best if r[4][-1][0]>140]; print('late',len(late)); 
for r in late[::max(1,len(late)//25)]: print(r)
