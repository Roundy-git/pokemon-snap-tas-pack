from sh import *
import oracle
W0i={0x1e00034:0,0x1e02035:1,0x1e04036:2}
def view(P):
    f=struct.unpack('>6f',P[8:32]); E=np.array(f[:3]); d=np.array(f[3:])-E; d/=np.linalg.norm(d); return E,math.atan2(d[0],d[2]),math.asin(d[1])
def scene(P):
    w=[struct.unpack('>I5f',P[0x20+24*i:0x38+24*i]) for i in range(12)]; m=[(W0i[a[0]],a[1],a[2]+3000,a[3],a[4]-5000,a[5]) for a in w if a[0] in W0i]; m.sort(key=lambda a:-a[0]); return m
