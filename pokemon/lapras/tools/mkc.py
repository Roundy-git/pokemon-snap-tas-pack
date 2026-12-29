# mkc.py out act_file minscore
import sys; A=sys.argv; sys.argv=['x','1','1']; sys.path[:0]=['/srv/lp','/tmp/w/emu']
from act3 import *
H=pickle.load(open(A[2],'rb')); C={}
for h in H:
    if h[1]>=int(A[3]): k=h[2][0]; C[h[2]]=(k,fy(k)[0]+h[2][1],h[2][2],h[1])
C=sorted(C.values(),key=lambda c:-c[3]); print(C); pickle.dump(C,open(A[1],'wb'))
