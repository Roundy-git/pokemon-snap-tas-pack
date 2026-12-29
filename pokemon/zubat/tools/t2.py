import sys; sys.argv=['t1.py','f2_a.p','1','40','60','.5']
from t1 import *
ini(); 
R=pickle.load(open('j3_10_60_3470.p','rb')); a,c=R[0][1],R[0][2]; print(R[0][0],a,c.round(2)); 
print(EY)
x=ev([51,.08,.39,.177,.466]); print(x[0],x[1],x[2].round(2),'dips',x[3],x[6])
q=x[2].copy(); q[8:]=[79,0,30]; print(score(2,q))
for dz in (0,3,6,9):
  for ph in (9,10,11,12):
    q2=q.copy(); q2[3]+=dz*.0; q2[3]=np.interp(EY[2]+dz*4.1-0,r[:,2],np.arange(len(r))); q2[7]=ph; v,x0,q3=anneal(2,3000,1,q2) if 0 else (score(2,q2)[0],0,0); print(dz,ph,round(v),end=' | ')
  print()
