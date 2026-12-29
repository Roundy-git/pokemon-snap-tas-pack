from raq import *
w=root=ldb(open('st/pa.wb','rb').read()); G_=[]; NY=16; N=64; CS=3.0; PIT=math.radians(18)
OY={8.:41,14.:127,21.:186,28.:122}
for at in OY:
  for k in range(NY):
    z=cpw(w); 
    for i,v in enumerate(z.v): v.st=GONE
    v=z.v[1]; v.st=IDLE; v.an=9; v.at=at; v.x,v.y,v.z=(-700.,100.,300.); v.yaw=k*2*math.pi/NY; z.c.eye[:]=(-700.,200.,600.)
    s,m=scene(z); M=np.asarray(s['mats']).reshape(-1,4,4)/65536.; V=s['verts']; g=np.zeros((N,N),np.uint8)
    for a_,a,b in s['seg']:
        if a_<0: continue
        T=s['tris'][a:b,:3]; P=np.c_[V[:,1:4],np.ones(len(V))]
        for t in T:
            q=np.array([P[i]@M[int(V[i,0])] for i in t])[:,:3]-np.array([-700.,100.+OY[at],300.])
            # camera on +z side looking -z, pitched down PIT
            u=q[:,0]; vv=q[:,1]*math.cos(PIT)-q[:,2]*math.sin(PIT); x=u/CS+N/2; y=vv/CS+N/2
            d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-9: continue
            X0,X1=int(max(0,x.min())),int(min(N-1,x.max()+1)); Y0,Y1=int(max(0,y.min())),int(min(N-1,y.max()+1))
            for iy in range(Y0,Y1+1):
                for ix in range(X0,X1+1):
                    px,py=ix+.5,iy+.5; a1=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))/d; b1=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))/d
                    if a1>=-.02 and b1>=-.02 and a1+b1<=1.02: g[iy,ix]=1
    G_.append(g); 
G_=np.array(G_); print(sorted(AV[9]),G_.sum((1,2))*9); print('\n'.join(''.join('#' if c else '.' for c in r) for r in G_[2][::-2]))
open('sil.h','w').write('static const unsigned char SIL[%d][%d][%d]={'%(4*NY,N,N)+','.join('{'+','.join('{'+','.join(map(str,r))+'}' for r in g)+'}' for g in G_)+'};\n')
