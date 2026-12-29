# real photo records at each odd step from r1 (exact states of the three)
from jp import *
import struct
S=pickle.load(open('st/sel.p','rb'))[0][2]; g=JG('od',80); g.load('r2'); a=g.z.t; bn=lambda k:' '.join(n for n,b in (('A',0x8000),('Z',0x2000),('R',0x10)) if k&b); n=len(S); D={}
while g.z.t-a<n-14: u=S[g.z.t-a]; g.step(bn(u[0]),u[1],u[2])
g.save('yo')
for wt in range(0,28):
    g.load('yo')
    for _ in range(wt): g.step('Z')
    T0=g.T(); g.step('A Z')
    for _ in range(8): g.step('Z')
    b=bytes(g.e.rd(0x800B0598,0x3a0)); f=np.frombuffer(b,'>f4',8)
    o=[]
    for i in range(3): q=b[0x20+24*i:0x38+24*i]; w=struct.unpack('>I',q[:4])[0]; o.append(((w>>13)&63,(w>>8)&31,w&255,*struct.unpack('>5f',q[4:])))
    k=round(o[0][3]*2) if 0 else tuple(round(x[3],2) for x in o)
    if k not in D: D[k]=(T0,wt,o,f.tolist(),b); print(T0,wt,k,[tuple(round(v,2) for v in x[4:]) for x in o],np.round(f[2:5],2))
pickle.dump(D,open('st/odd2.p','wb')); g.e.close()
