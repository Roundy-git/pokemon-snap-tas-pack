# score with middle stopped late (bounce 1 of the forgiving aim), TAS left; best over photo moment and cart spot
from gsc import *
J=[];n=[]
for TR in (294,295,296,297):
    for TM in (249,251,252,253,254,255):
        for K in (314,316,318):
            for p in (1.226,1.232): J.append((TM,TR,299,57,K,p+.0008*(K-316),.19)); n.append((TR,TM))
g=G(J,pits=(-.045,-.025),ny=6,dy=.01); o={}
for a,x in zip(n,g): o[a]=max(x,o.get(a,0))
for TR in (294,295,296,297): print('right',TR,[(TM,o[TR,TM]) for TM in (249,251,252,253,254,255)])
