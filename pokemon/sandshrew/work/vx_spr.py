import sys; sys.path[:0]=['/srv/sim/s','/srv/v']
import lib,ctypes as C,numpy as np,pickle
S=C.CDLL('/srv/v/libspr.so'); FR={0:[0,8,16,24,32],1:[5,25],2:list(range(0,37,4)),3:list(range(0,15)),4:list(range(0,52,3)),5:[0,5],6:list(range(0,45,3)),7:list(range(0,54,3))}
L=[(37,a,float(t)) for a in FR for t in FR[a]]; P=lib.poses(L,'volcano'); out=np.zeros((len(L),3,24,64),np.uint64)
for i,p in enumerate(P):
    m=p['mats'].reshape(-1,4,4)/65536.; v=p['verts']; w=np.einsum('ij,ijk->ik',np.c_[v[:,1:4],np.ones(len(v))],m[v[:,0]])[:,:3].astype(np.float32).copy(); t=p['tris'][:,:3].astype(np.int32).copy()
    for j,d in enumerate((195.,250.,340.)):
        for k in range(24):
            o=np.zeros(64,np.uint64); S.ras(w.ctypes.data_as(C.c_void_p),t.ctypes.data_as(C.c_void_p),len(t),C.c_float(k*np.pi/12),C.c_float(d),o.ctypes.data_as(C.c_void_p)); out[i,j,k]=o
open('/srv/v/spr.bin','wb').write(out.tobytes()); base=[];n=0
for a in range(8): base.append(n); n+=len(FR[a])
open('/srv/v/sprb.h','w').write('#define NF %d\nstatic const int SB[8]={%s}; static const int SNF[8]={%s}; static const float SDT[8]={8,20,4,1,3,5,3,3};\n'%(n,','.join(map(str,base)),','.join(str(len(FR[a])) for a in range(8))))
for r in out[SBX:=base[7]+10,1,6][::-1][14:50:2]: print(''.join('#' if int(r)>>x&1 else '.' for x in range(64)))
print(n,[sum(bin(int(r)).count('1') for r in out[base[7]+10,1,k]) for k in range(0,24,3)])
