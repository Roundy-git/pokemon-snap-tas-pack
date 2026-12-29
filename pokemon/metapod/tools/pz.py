import sys; sys.argv=['x','1','1']
from jo import *
import struct
for n in ('Y0','Y1'):
    log,r=pickle.load(open(n+'.r','rb')); Q=replay(log); B=r[3][1][1]; print(n,Q.m.n,Q.m.s)
    for i in range(12):
        w,at,x,y,z,yaw=struct.unpack('>I5f',B[0x20+24*i:0x38+24*i])
        if w>>19==11: print(hex(w),at,round(x),round(y,1),round(z))
