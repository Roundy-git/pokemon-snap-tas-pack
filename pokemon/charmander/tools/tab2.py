from tab import *
from rsc import C,PR
def grid(T,x0=-8800,x1=-6900,z0=600,z1=1900):
    k=T[T[:,6]>0]; H_,_,_=np.histogram2d(k[:,3],k[:,5],bins=[np.arange(x0,x1,100),np.arange(z0,z1,100)])
    print('      x '+' '.join('%4d'%(x//10) for x in np.arange(x0,x1-100,100)))
    for j in range(H_.shape[1]): print('z%5d '%(z0+100*j),' '.join('%4d'%v if v else '   .' for v in H_[:,j]))
for p in (4.40,4.55,4.65,4.75):
    E=C[PR.searchsorted(p)]; print(p,E.round()); grid(table(list(E),yaws=np.arange(-2.4,.6,.015),pits=np.arange(-.7,.62,.015)))
