# silhouettes of a Squirtle for every notice time (0..40) and a few other poses, 16 yaws, 64x64 cells of 3 units, centred on the collision centre
from raq import *
from multiprocessing import Pool
import evq; NY=16; N=64; CS=3.0; PIT=math.radians(18)
CL=[(9,float(k)) for k in range(41)]+[(0,0.),(4,0.),(4,8.),(10,10.),(10,30.),(5,20.),(5,50.),(6,4.),(6,16.),(6,34.),(7,0.),(8,6.),(8,24.),(8,42.),(0,0.),(0,0.),(0,0.),(0,0.),(0,0.)]
def job(ck):
    c,k=ck; an,at=c; z=ldb(open('st/pa.wb','rb').read())
    for i,v in enumerate(z.v): v.st=GONE
    for t in z.it: t.state=0
    v=z.v[1]; v.st=IDLE; v.an=an; v.at=at; v.x,v.y,v.z=(-700.,100.,300.); v.yaw=k*2*math.pi/NY; VL.offp(C.byref(z),1); cy=v.cy; z.c.eye[:]=(-700.,200.,600.)
    s,m=scene(z); M=np.asarray(s['mats']).reshape(-1,4,4)/65536.; V=s['verts']; g=np.zeros((N,N),np.uint8); P=np.c_[V[:,1:4],np.ones(len(V))]
    W=np.einsum('ij,ijk->ik',P,M[V[:,0].astype(int)])[:,:3]-np.array([-700.,cy,300.]); U=np.c_[W[:,0]/CS+N/2,(W[:,1]*math.cos(PIT)-W[:,2]*math.sin(PIT))/CS+N/2]
    gx,gy=np.meshgrid(np.arange(N)+.5,np.arange(N)+.5)
    for a_,a,b in s['seg']:
        if a_<0: continue
        for t in s['tris'][a:b,:3]:
            x,y=U[t,0],U[t,1]; d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-9: continue
            a1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/d; b1=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/d; g[(a1>=-.02)&(b1>=-.02)&(a1+b1<=1.02)]=1
    return g
if __name__=='__main__':
    J=[(c,k) for c in CL for k in range(NY)]; t=time.time()
    with Pool(4) as p: G_=np.array(p.map(job,J,8))
    print(G_.shape,time.time()-t,G_.sum((1,2)).reshape(-1,NY).mean(1).round()); G_.tofile('/srv/v/sil.bin')
