import sys,ctypes as C,io,contextlib; sys.path.insert(0,'/tmp/w')
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): import hm
x0,x1,z0,z1,st=15,125,-110,75,.05
ty,h,_=hm.raster(x0,x1,z0,z1,st); al=(~np.isin(ty,list(hm.FORB))).astype('u1').copy()
from scipy import ndimage as nd
L=C.CDLL('/tmp/w/libai.so'); L.sim.argtypes=[C.c_void_p,C.c_int,C.c_int]+[C.c_double]*6+[C.c_uint,C.c_int,C.c_int,C.c_void_p]
br=ty==0x7f4c00; dist=nd.distance_transform_edt(~br[::4,::4])*st*4
def D(P): return dist[((P[...,1]-z0)/st/4).astype(int),((P[...,0]-x0)/st/4).astype(int)]
def run(p,yaw,N,T,ev=60):
    o=np.zeros((N,T//ev+1,2),'f4')
    for k in range(N): L.sim(al.ctypes.data,al.shape[1],al.shape[0],x0,z0,st,p[0],p[1],yaw,k*2654435761%2**32,T,ev,o[k].ctypes.data)
    return o[:,:T//ev]
if __name__=='__main__':
    for n,p,yaw in(('A (sign, first)',(47.78,-38.34),0),('B (second)',(54.82,-15.46),.9)):
        i=int((p[1]-z0)/st),int((p[0]-x0)/st); print(n,hex(ty[i]))
        o=run(p,yaw,3000,18000)
        d=D(o)
        for sec in(30,60,120,180,300): m=d[:,:sec]; print('  ',sec,'s: ever >1 unit off bank %.1f%%  >3 %.1f%%  >8 %.1f%%  >15 %.1f%%'%tuple(100*(m>k).any(1).mean() for k in(1,3,8,15)), 'log area %.1f%%'%(100*((np.hypot(o[:,:sec,0]-62,o[:,:sec,1]-37)<14)).any(1).mean()) if n[0]=='B' else 'south lobe %.1f%%'%(100*((np.hypot(o[:,:sec,0]-60,o[:,:sec,1]+34)<4)).any(1).mean()))
        np.save('traj_%s.npy'%n[0],o[:400])
