import sys; i=int(sys.argv[1]); sys.argv=['x','1','1']
from jo import *
import glob
P={}
for f in glob.glob('jo_*.p')+glob.glob('k_*.p')+glob.glob('l_*.p'):
    for p in pickle.load(open(f,'rb')): P[tuple(p[1:6])]=p
P=sorted(P.values(),key=lambda p:p[1:6])[i::4]; O=[]
for p in P:
    Q=replay(p[6]); a,b=sur(Q); O.append((a,)+tuple(p[1:7])+(b,))
pickle.dump(O,open('rr_%d.p'%i,'wb'))
