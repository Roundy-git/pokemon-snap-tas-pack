from take import *; from aimz import sc
from lib import mons_of,view_of
import sys
st_,tag=sys.argv[1:3]; P=pickle.load(open('ph_%s.p'%tag,'rb')); d=P['plan']; w=ldw('w_%s.p'%st_); w.nrand=0; L,z=lst(w,d['acts'],d['S']); b=P['b']
M=mons_of(b); v=view_of(b); print('rec eye',v[0],'at',v[1],v[2:]); print('sim eye',z.c.eye[:],'at',z.c.at[:])
for m in M: print({k:(np.round(x,2) if k!='pos' else [round(q_,1) for q_ in x]) for k,x in m.items()})
for v_ in z.v: print(v_.an,round(v_.at,1),round(v_.x,1),round(v_.y,1),round(v_.z,1),round(v_.yaw,2))
r=sc(z); print('sim',r.total,sd(r)); 
s,m=compose('volcano',3,[dict(q_,time=near(q_['anim'],q_['time'])) for q_ in M],(0,0,0)); prep(s); r=fast(s,v[0],v[1],m); print('record in sim',r.total,sd(r)); its=[struct.unpack('>I3f',b[0x140+16*k:0x150+16*k]) for k in range(6)]; print('items',[(hex(t[0]),[round(x) for x in t[1:]]) for t in its if t[0]>>16!=0xff00])
