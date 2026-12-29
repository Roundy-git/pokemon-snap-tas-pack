import struct,numpy as np,math
d=open('/tmp/m/ram.bin','rb').read()
W=lambda a:struct.unpack('>I',d[a&0x7fffff:(a&0x7fffff)+4])[0]
F=lambda a:struct.unpack('>f',d[a&0x7fffff:(a&0x7fffff)+4])[0]
hm=W(0x800E6B30); print(hex(hm),[hex(W(hm+4*i)) for i in range(6)])
tree=W(hm+4); 
def ground(x,z):
    X,Z=x/100,z/100; n=tree
    while 1:
        if F(n)*X+F(n+4)*Z+F(n+8)<=0: p,c=W(n+0x18),W(n+0x10)
        else: p,c=W(n+0x14),W(n+0xc)
        if p: break
        if not c: return 0,-1
        n=c
    h=-(F(p)*X+F(p+4)*Z+F(p+12))/F(p+8) if F(p+8) else 0
    return h*100,(W(p+16)>>8)&0xffffff
S=10; xs=np.arange(-1500,3001,S); zs=np.arange(-1500,4501,S)
H=np.zeros((len(zs),len(xs)),'f4'); T=np.zeros((len(zs),len(xs)),'i4')
for i,z in enumerate(zs):
    for j,x in enumerate(xs): H[i,j],T[i,j]=ground(x,z)
np.savez('/tmp/m/g10.npz',H=H,T=T,xs=xs,zs=zs)
import collections; print({hex(k&0xffffff):v for k,v in collections.Counter(T.ravel().tolist()).items()})
for g in((2457.3,-585.4),(1801.4,1588),(-648.7,3039.9),(1322.1,3523.8)): h,t=ground(*g); print(g,h,hex(t))
