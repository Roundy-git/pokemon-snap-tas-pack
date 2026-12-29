import sys; sys.argv=['x','1','1']
from full import *
for m0 in (.2,.24,.28):
    S=Sim(); dashto(S,m0); print('m0',m0)
    for k,seq,na in ((1,(),48),(2,(),48),(0,(CR,),40),(3,(CL,),50)):
        for t in range(3):
            v,Q,x=aimthrow(S,k,seq,na,R,rng=rng,tries=120); print(k,round(v),x,Q and (round(Q.z.m,3),round(Q.z.cp,2),round(Q.z.pitch,2),Q.z.rx,Q.z.ry,Q.m.s))
            if v<63: break
        if Q is None: break
        S=Q
