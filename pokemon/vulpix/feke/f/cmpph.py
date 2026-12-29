import sys,struct; from aimz import *
tag=sys.argv[1]; d=pickle.load(open('ph_%s.p'%tag,'rb')); f=struct.unpack('>40f',d['b'][8:168]); W=ldw('/tmp/%s.wb'%tag); W.nrand=0; z,_=runz(W,d['plan']['S']); print('game cam',[round(x,2) for x in f[:6]]); print('sim cam',[round(x,2) for x in list(z.c.eye)+list(z.c.at)])
print('game',[round(x,2) for x in f[6:36] if abs(x)>1e-3]); print('sim',[(round(v.x,2),round(v.y,2),round(v.z,2),round(v.yaw,2),round(v.at,2)) for v in z.v]); r=sc(z,True); print(r.total,sd(r)); r=sc(z); print(r.total,sd(r)); print(d['sc']['score'],d['sc']['clr'][:3],d['sc']['tot'][:3])
