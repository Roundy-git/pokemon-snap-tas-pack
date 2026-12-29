import sys; A=sys.argv; sys.argv=['x']
from gsc import *
C=[(249,296,TL,IL,K,1.230,.189) for TL in (298,299,300) for IL in range(55,63) for K in (316,)]
g=G(C,pits=(-.05,-.03,-.01),ny=6,dy=.012)
for i in range(0,len(C),8): print('left stopped at',C[i][2],{c[3]:x for c,x in zip(C[i:i+8],g[i:i+8])})
