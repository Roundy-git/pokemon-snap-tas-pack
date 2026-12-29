import sys; k=int(sys.argv[1]); sys.argv=['x']
from j12 import *; import struct
P=pickle.load(open('st/PH0.p','rb')); sc,(b,inp,p,v,wt,T1)=P[k]; f=np.frombuffer(b,'>f4',8).astype(float); print(sc,wt,'eye',f[2:5],'at',f[5:8],'yaw',math.atan2(f[5]-f[2],f[7]-f[4]),'pit',math.atan2(f[6]-f[3],math.hypot(f[5]-f[2],f[7]-f[4])))
for dc in range(-3,8):
    q=cpy(r1); S=seq(p); S=S+[(0x2000,0,0)]*20
    for u in S[:N+dc]: co.step(q,*u)
    print(4980+dc,np.round(q.eye[:],2),round(math.atan2(q.at[0]-q.eye[0],q.at[2]-q.eye[2]),4),round(q.vib,2),q.m,round(math.atan2(q.at[1]-q.eye[1],math.hypot(q.at[0]-q.eye[0],q.at[2]-q.eye[2])),4))
for i in range(6):
    q=b[0x20+24*i:0x38+24*i]
    if q[:4]!=b'\xff'*4 and any(q): w=struct.unpack('>I',q[:4])[0]; print(hex(w),w>>19,[round(x,3) for x in struct.unpack('>5f',q[4:])])
print('plan'); [print(m) for m in Q]
m=meta(b); s=compose('cave',4,Q,tuple(f[2:5])); r=fast(s[0],f[2:5],f[5:8],s[1]); print('sim plan mons, real cam',r.total,r.clr[:3])
