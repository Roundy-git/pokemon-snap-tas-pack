import sys; ST=sys.argv[1]; T6=sys.argv[2]; sys.argv=['x','1','0',ST,T6]
from j24 import *; import struct
P=pickle.load(open('st/PX0_%s.p'%ST,'rb'))
for sc,(b,inp,p,v,wt,T1) in P[:3]:
    f=np.frombuffer(b,'>f4',8).astype(float); M=mons_of(b)[:3]; q9,_=fly(seq(p)); s,m=compose('cave',4,M,f[2:5]); r=fast(s,f[2:5],f[5:8],m)
    s2,m2=compose('cave',4,Q,q9[:3]); s3,m3=compose('cave',4,M,q9[:3]); y=lambda e,a:(round(math.atan2(a[0]-e[0],a[2]-e[2]),4),round(math.atan2(a[1]-e[1],math.hypot(a[0]-e[0],a[2]-e[2])),4))
    print('real',sc,'sim on the real record',r.total,r.clr[:3],'| planned poses',fast(s2,q9[:3],q9[3:],m2).clr[:3],'| real poses planned camera',fast(s3,q9[:3],q9[3:],m3).clr[:3])
    print('  eye',f[2:5].round(2),q9[:3].round(2),'dir',y(f[2:5],f[5:8]),y(q9[:3],q9[3:]))
    for a,c in zip(M,Q): print('  ',a['time'],c['time'],np.round(np.array(a['pos'])-c['pos'],2),round(a['yaw']-c['yaw'],3))
