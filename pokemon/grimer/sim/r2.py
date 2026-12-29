import pickle,numpy as np,math,struct; from PIL import Image
D={}
for k in range(4): D.update(pickle.load(open('gk1_%d.p'%k,'rb')))
T=D['terrain'][0].astype('f8').reshape(-1,3,3); p=open('best_sim.bin','rb').read(); e=np.array(struct.unpack('>6f',p[8:32])); E=e[:3]; f=e[3:]-E; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
W,H=960,720; Z=np.full((H,W),1e9); I=np.zeros((H,W,3),'u1'); F=H/2/math.tan(math.pi/12); lt=np.array([-.4,.8,.45]); lt/=np.linalg.norm(lt)
def draw(t,col):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; s=.45+.55*np.abs(n@lt); v=t-E; c=np.stack([v@r,v@u,v@f],-1)
    for a,q in zip(s,c):
        P=[]   # clip near plane
        for i in range(3):
            A,B=q[i],q[(i+1)%3]
            if A[2]>10: P.append(A)
            if (A[2]>10)!=(B[2]>10): w=(10-A[2])/(B[2]-A[2]); P.append(A+w*(B-A))
        for i in range(1,len(P)-1):
            X=[W/2+F*o[0]/o[2] for o in(P[0],P[i],P[i+1])]; Y=[H/2-F*o[1]/o[2] for o in(P[0],P[i],P[i+1])]; iz=[1/o[2] for o in(P[0],P[i],P[i+1])]
            x0,x1,y0,y1=max(0,int(min(X))),min(W-1,int(max(X))+1),max(0,int(min(Y))),min(H-1,int(max(Y))+1); d=(Y[1]-Y[2])*(X[0]-X[2])+(X[2]-X[1])*(Y[0]-Y[2])
            if x0>x1 or y0>y1 or abs(d)<1e-9: continue
            yy,xx=np.mgrid[y0:y1+1,x0:x1+1]; a1=((Y[1]-Y[2])*(xx-X[2])+(X[2]-X[1])*(yy-Y[2]))/d; a2=((Y[2]-Y[0])*(xx-X[2])+(X[0]-X[2])*(yy-Y[2]))/d; a3=1-a1-a2; m=(a1>=0)&(a2>=0)&(a3>=0); z=1/np.maximum(a1*iz[0]+a2*iz[1]+a3*iz[2],1e-9); S=Z[y0:y1+1,x0:x1+1]; m&=z<S; S[m]=z[m]; I[y0:y1+1,x0:x1+1][m]=(np.array(col)*a).astype('u1')
draw(T,(70,95,90))
for i in range(3):
    w,t,x,y,z,yw=struct.unpack('>I5f',p[0x20+24*i:0x38+24*i]); m=D[((w>>13)&63,float(int(t)))].reshape(-1,3,3).astype('f8'); c,s=math.cos(yw),math.sin(yw); draw(np.stack([m[...,0]*c+m[...,2]*s,m[...,1],-m[...,0]*s+m[...,2]*c],-1)+[x,y,z],[(235,150,200),(255,190,90),(120,200,255)][i])
im=Image.fromarray(I); im.save('sim4440.png')
