import sys; sys.argv=['x','1','1']
import jo; from jo import *
import struct
for n in ('Y0','Y1'):
    log,r=pickle.load(open(n+'.r','rb')); Q=replay(log); B=r[3][1][1]; f=struct.unpack('>8f',B[:32]); print(n,'game',r[3][0],r[3][2]['clr'][:4],r[3][2]['same'],'eye',f[2:5],'sim eye',Q.z.eye[:]); print([struct.unpack('>I5f',B[0x20+24*i:0x38+24*i])[1:] for i in range(4)],pose_of(Q.m))
    for y in (0,.2,.3,.37,.45): jo.YO=y; d=det(Q); print(y,d.total,list(d.clr)[:4],d.size,d.same,d.posepts)
