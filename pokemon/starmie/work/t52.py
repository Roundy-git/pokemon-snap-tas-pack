# reachable best: swim 0, S1 facing choices, fine x
from t48 import *
if __name__=='__main__':
    J=[(d1,np.radians(6*u),np.radians(6*v),0,x) for d1 in(2.62,2.89,-2.46,-2.74) for u,v in((0,0),(1,0)) for x in range(11366,11412,3)]
    with mp.get_context('fork').Pool(4) as p: R=p.map(job,J,2)
    R.sort(key=lambda r:-r[0][0])
    for z,a in R[:12]: print(z[0],a[4],np.round(z[1:],3),'S1',a[0],'turn',round(float(np.degrees(a[1]))))
