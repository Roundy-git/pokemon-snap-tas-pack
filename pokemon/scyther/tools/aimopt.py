import sys,pickle,struct; sys.path.insert(0,'/tmp/w/emu'); F=sys.argv[1]; I=int(sys.argv[2]); sys.argv=['x','A','1','1','0']
from opt import *
ph=pickle.load(open(F,'rb'))[I][-1]; p=ph[:0x3a0]; v=struct.unpack('>6f',p[8:32]); t,x,y,z,yw=struct.unpack('>5f',p[0x24:0x38]); k=round(t/.65); D=np.array([x,y,z])
def E(a,D=D,ey=None,k=k):
    n=len(a); q=np.zeros((n,7)); q[:,:3]=v[:3] if ey is None else ey; q[:,3:5]=a; q[:,5]=k; q[:,6]=yw; o=evn(q,D); s,t=score(o); return s,o
d=np.array(v[3:])-v[:3]; a0=np.array([math.atan2(d[0],d[2]),math.asin(d[1]/np.linalg.norm(d))]); s,o=E(a0[None]); c=D+[0,95,0]-v[:3]; b0=np.array([math.atan2(c[0],c[2]),math.asin(c[1]/np.linalg.norm(c))])
print('now',s,o[0],'k',k,'off',np.round(a0-b0,3))
g=[(i,j) for i in np.arange(-.16,.161,.02) for j in np.arange(-.2,.17,.02)]; s,o=E(b0+np.array(g))
M=s.reshape(17,-1); print('cols oy',np.round(np.arange(-.2,.17,.02),2).tolist()); 
for i,r in enumerate(M): print('%5.2f'%(-.16+.02*i),*['%4d'%x if x>4300 else '  . ' for x in r])
i=np.argsort(-o[:,3]*(s>4300))[:5]; print([(g[j][0].round(2),g[j][1].round(2),int(s[j]),int(o[j,3])) for j in i])
mv=np.array([.77*0+1.95,-.45,-2.4])  # per step at normal
L=pickle.load(open(F,'rb'))[I][3]
Ey=np.array([l[3][:3] for l in L if l[4] or 1]); TT=np.array([l[0] for l in L]); u=(Ey[-12]-Ey[0])/(TT[-12]-TT[0]); print('eye step',u.round(2),'eye',np.round(v[:3],1))
gg=np.array([(i,j) for i in np.arange(-.05,.051,.01) for j in np.arange(-.12,.07,.01)])
for dy in (0,-5,-10,-15):
    r=[]
    for st in (-15,-10,-5,0,5,10,15):
        ey=np.array(v[:3])+u*st; DD=D+[0,dy,0]; c=DD+[0,95,0]-ey; bb=np.array([math.atan2(c[0],c[2]),math.asin(c[1]/np.linalg.norm(c))]); s,o=E(bb+gg,DD,ey); r.append((st,int(s.max()),int((s==s.max()).sum()),int(o[s==s.max()][:,3].max())))
    print('dy',dy,r)
g=np.array([(i,j) for i in np.arange(-.08,.081,.005) for j in np.arange(-.14,.1,.005)]); s,o=E(b0+g); i=np.argsort(-s*10000-o[:,3])[:12]; print('fine',[(round(float(g[j][0]),3),round(float(g[j][1]),3),int(s[j]),int(o[j,3])) for j in i])
