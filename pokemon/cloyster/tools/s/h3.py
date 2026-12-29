import sys; ARG=sys.argv[1:]; sys.argv=['x']
from F import *
import multiprocessing as mp
S12,S23,A=pickle.load(open('/tmp/cl/s/K4.p','rb')); LL=np.linspace(0,1,21)
def mk(q,l,k12,k23,extra=0,H=114):
    k3=np.interp(q,4.3+.0025*np.arange(261),A[:,int(round(l*20)),20])+extra; e=eye([q,l,H]); m={}
    for k,kk in((1,k3+k23+k12),(2,k3+k23),(3,k3)):
        kk=int(round(kk)); m[k]=(*PP[k-1][kk],kk*math.pi/60,.8*kk%59)
    return dict(i=int(k3),eye=e,m=m)
if __name__=='__main__':
    K=[(q,l,k12,k23) for k12,k23 in((144,117),(152,117),(158,117),(152,123)) for l in(.85,1) for q in(4.505,4.52,4.535)]
    masks=[int(x) for x in ARG[0].split(',')]; it=int(ARG[1])
    J=[(mk(*k),m,0,s,it) for k in K for m in masks for s in(1,2,3)]; N=[(k,m) for k in K for m in masks for s in(1,2,3)]
    with mp.Pool(4) as p: X=p.map(job,J,1)
    B={}
    for (k,m),x in zip(N,X):
        if x[0]>B.get((k,m),(0,))[0]: B[k,m]=(round(x[0]),x[1],x[3].round(2).tolist())
    for k in K: print(k,B[k,masks[0]][1],[(m,B[k,m][0]) for m in masks],B[k,masks[0]][2])
