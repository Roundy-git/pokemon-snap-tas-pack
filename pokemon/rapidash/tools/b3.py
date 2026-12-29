from rl import *; import numpy as np
e=Biz('b3',secs=60); e.step(); e.load('/srv/bz/w/S0.State')
for n in range(30): e.step('',0,40 if n>10 else 0)
c=cart(e); r=b''.join(e.rd(0x80000000+k*256,256) for k in range(0x3000,0x4000)); f=np.frombuffer(r,'>f4').astype('f8'); E=np.array(c['eye']); d=np.array(c['at'])-E; d/=np.linalg.norm(d)
V=np.stack([f[:-2],f[1:-1],f[2:]],1)-E; V[~np.isfinite(V)]=1e9; V=np.clip(V,-1e9,1e9); D=np.linalg.norm(V,axis=1); g=np.nonzero((D>300)&(D<5000)&((V@d)/D>.97))[0]
print(c['eye'],d,[(hex(0x80300000+4*i),D[i].round(),(V[i]/D[i]).round(3)) for i in g][:10]); e.close()
