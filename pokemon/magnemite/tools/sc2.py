from sg2 import *
import numpy as np
for nm,legs in(('c3',[(71,1.49,9,300),(1e9,2.0,0,0)]),('d3',[(113,1.49,9,300),(1e9,2.0,0,0)]),('d3',[(10,1.9,9,300),(1e9,2.0,0,0)])):
    sc=pickle.load(open(W+nm+'.sc','rb')); S_=Sc(*sc); n,ld,J,ar,fl=S_.run(legs); print(nm,n,ld,J,ar,fl)
    for k in range(20,200,15):
        E=o9.CT[k]; P=o9.O3[k]; print(k,E[:5].round(2).tolist(),'dL %.0f'%math.dist((E[0],E[1]-100,E[2]),(P[0,0],0,P[0,1])),'M1',P[0].round(1).tolist(),'M3',P[2].round(1).tolist(),'d13 %.0f'%np.hypot(*(P[0,:2]-P[2,:2])))
