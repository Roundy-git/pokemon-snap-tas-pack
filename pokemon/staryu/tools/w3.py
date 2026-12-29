from final1 import *
X.par.argtypes=[ct.POINTER(CC),ct.c_int]
D=pickle.load(open('D_P5f.38.p','rb')); c=load(D); print(D['lat'],D['sm'],D['sR'],c.blk,c.m,c.ms,c.at,list(c.tl),list(c.ev),list(c.ki),list(c.t))
for i in range(110):
    X.cstep(ct.byref(c),D['sm'],D['lat'])
    if i%10==0 or c.blk==5 and .079<c.m<.083: print(i,c.blk,c.m,c.ms,X.par(ct.byref(c),0),val(c.blk,0,c.m),c.at)
