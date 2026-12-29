# outline tables

from real import *
NT,NY,NC_=24,48,48; T=[60.4+.2*i for i in range(NT)]; HW=.24; D=450.; H=272.
def prof(p,yaw):
    m=place(p,(0.,0.,0.),yaw).reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; q=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])[:,:3]
    # camera at (0,H,-D) looking +z ; angle to +x
    a=np.arctan2(q[:,0],q[:,2]+D); d=np.hypot(q[:,0],q[:,2]+D); el=np.arctan2(q[:,1]-H,d); t=p['tris'][:,:3]
    X=(np.arange(NC_)+.5)/NC_*2*HW-HW; lo=np.full(NC_,9.); hi=np.full(NC_,-9.)
    for i,j in ((0,1),(1,2),(2,0)):
        A,B,EA,EB=a[t[:,i]],a[t[:,j]],el[t[:,i]],el[t[:,j]]
        for k,x in enumerate(X):
            c=(np.minimum(A,B)<=x)&(np.maximum(A,B)>=x)&(A!=B)
            if c.any(): e=EA[c]+(EB[c]-EA[c])*(x-A[c])/(B[c]-A[c]); lo[k]=min(lo[k],e.min()); hi[k]=max(hi[k],e.max())
    return lo,hi
if __name__=='__main__':
    PS=poses([(132,7,round(t,1)) for t in T],'cave'); O=np.zeros((NT,NY,NC_,2),np.float32)
    def f(i): return [prof(PS[i],2*math.pi*j/NY) for j in range(NY)]
    with mp.Pool(4) as pl:
        for i,r in enumerate(pl.map(f,range(NT))): O[i]=np.array(r).transpose(0,2,1)
    O.tofile('prof.bin'); ar=np.maximum(0,O[...,1]-O[...,0]).sum(-1)*2*HW/NC_
    P0=(-880.,820.); d=-.88; R=[]
    for i in (3,7,11,16):
        for j in range(0,NY,8):
            e=(P0[0]-D*math.sin(d),1000.+H,P0[1]-D*math.cos(d)); M=[dict(id=132,anim=7,time=round(T[i],1),pose=14,pos=(P0[0],1000.,P0[1]),yaw=(d+2*math.pi*j/NY)%(2*math.pi))]; s,m=compose('cave',1,M,e); r=max((fast(s,e,at_of(e,d,p),m) for p in (-.45,-.4,-.35,-.3)),key=lambda r:r.clr[0]); R.append((round(T[i],1),j,r.tot[0],r.clr[0],round(float(r.tot[0]/ar[i,j])),round(float(O[i,j,:,0].min()),2),round(float(O[i,j,:,1].max()),2)))
    print(*R,sep='\n')
