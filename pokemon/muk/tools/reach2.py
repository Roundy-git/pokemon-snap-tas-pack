import numpy as np,ctypes as ct
from PIL import Image
g=np.load('g10.npz');T=g['T'];xs,zs=g['xs'],g['zs'];ok=(T==0x7f4c00).astype('u1').copy();h,w=ok.shape;F=ct.CDLL('./fl.so');v=ct.c_void_p
F.fl.argtypes=[v,ct.c_int,ct.c_int,ct.c_double,ct.c_double,v,v,ct.c_int]
sp=[(2457.3,-585.4),(1801.4,1588),(-648.7,3039.9),(1322.1,3523.8)];Ms=[];Gs=[];im=np.stack([ok*70]*3,-1).astype('u1')
for i,(x,z) in enumerate(sp):
    s=np.zeros((h,w),'u1');q=np.zeros(h*w,'i4');p=round((z-zs[0])/10)*w+round((x-xs[0])/10);s.flat[p]=1;q[0]=p
    n=F.fl(ok.ctypes.data,h,w,13.,8.,s.ctypes.data,q.ctypes.data,1);Gs.append(s.copy())
    n=F.fl(ok.ctypes.data,h,w,18.9,8.,s.ctypes.data,q.ctypes.data,n);Ms.append(s)
    for nm,A in(('G',Gs[-1]),('M',s)): print(i+1,nm,A.sum(),xs[A.any(0)][[0,-1]],zs[A.any(1)][[0,-1]])
    im[s>0]=[(255,80,80),(80,255,80),(80,140,255),(255,255,80)][i];im[(s>0)&(Gs[-1]==0)]=(255,255,255)
from scipy.spatial import cKDTree
A,B=np.argwhere(Ms[0])*10,np.argwhere(Ms[1])*10;d,j=cKDTree(A).query(B);k=d.argmin();print('closest 1-2',d.min(),B[k][::-1]+[-1500,-1500],A[j[k]][::-1]+[-1500,-1500])
Image.fromarray(im[::-1]).resize((w*2,h*2),0).save('reach2.png');np.savez('r10.npz',M=Ms,G=Gs)
