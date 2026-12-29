import sys,pickle; sys.path[:0]=['/srv/jp','/srv/sim/s','/srv/bz/score']
from per import ser
import numpy as np
PER={'s':153.55,'5':232.25,'6':226.}
OBJ={'s':('s8024ee10',3362),'5':('s802372c8',3524),'6':('s80229240',3772)}
def fit(k):
    o,a=OBJ[k]; T,X=ser(o,a,4742); T=T.astype(float); ok=np.r_[True,np.abs(np.diff(X[:,0]))<60]; T=T[ok];X=X[ok]
    u=np.exp(1j*X[:,3]); Y=np.c_[X[:,:3],u.real,u.imag]
    b=[]
    for l in np.arange(PER[k]-8,PER[k]+8,.05):
        m=T>T[0]+l+ (0 if k=='s' else 0); e=np.abs(np.stack([np.interp(T[m]-l,T,Y[:,c]) for c in range(3)],1)-Y[m,:3]).max(1); b.append((np.percentile(e,90),e.max(),l))
    return min(b),T,Y
if __name__=='__main__':
    for k in 's56':
        b,T,Y=fit(k); print(k,b)
        l=b[2]; m=T>T[0]+l; e=np.abs(np.stack([np.interp(T[m]-l,T,Y[:,c]) for c in range(3)],1)-Y[m,:3]).max(1)
        print([(int(t),round(float(v),1)) for t,v in zip(T[m][::30],e[::30])])
