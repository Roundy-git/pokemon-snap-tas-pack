from live import *
import A
sp=min((s for s in A.spots(4) if s[1]==0 and s[2]==1),key=lambda s:abs(s[0]-.6523))
c=newblk(3,1.0,0.001)
import copy
def cp(c): d=CC(); ct.memmove(ct.byref(d),ct.byref(c),ct.sizeof(c)); return d
X.cstep(c,.000375,.5)
s=cp(c); n=0
while s.m<.66: X.cstep(s,.000375,.5); n+=1
print(n,s.m,X.par(ct.byref(s),0),A.val(4,0,s.m))
s=cp(c); n=0
while s.m<.66: X.cstep(s,.001125,.5); n+=1
print(n)
X.par.argtypes=[ct.POINTER(CC),ct.c_int]
S=psrch(c,.000375,.000375,.001125,sp,4,200,900,maxiv=3,it=300000); print(len(S),S[:4])
