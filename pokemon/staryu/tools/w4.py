from cs import *
c=newblk(3,1.0,.001); n=0
X.cstep(ct.byref(c),.001125,.3)
while c.m<.30:
    X.cstep(ct.byref(c),.001125,.3); n+=1
    if c.m>.28 : print(n,c.m)
