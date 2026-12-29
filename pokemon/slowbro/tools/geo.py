import numpy as np,pickle,sys; sys.path.insert(0,'/tmp/w')
import hm; from scipy import ndimage as nd; from scipy.spatial import cKDTree
x0,x1,z0,z1,st=20,80,-60,45,.1
ty,h,pid=hm.raster(x0,x1,z0,z1,st); al=~np.isin(ty,list(hm.FORB)); lab,n=nd.label(al)
def reg(p): 
    l=lab[int((p[1]-z0)/st),int((p[0]-x0)/st)]; i,j=np.nonzero(lab==l); return np.stack([x0+j*st,z0+i*st],1)
A=reg((41.4,-41.5)); B=reg((56.3,-22.6))
E={}
for t in 'nld':
    L,_=pickle.load(open('ride_%s.p'%t,'rb'))
    for r in L:
        if r[5]: e,w=r[4],r[5]; E.setdefault(t,[]).append((e[0]/100+w[0],e[2]/100+w[2],r[1]+r[2]))
for t in E: E[t]=np.array(E[t]); E[t]=E[t][(E[t][:,2]>0)&(E[t][:,2]<5.13)]; print(t,len(E[t]))
# eyes: interpolate between l and d by progress
if __name__=='__main__':
    l,d=E['l'],E['d']; hi=min(l[-1,2],d[-1,2]); q=np.arange(.6,hi,.01)
    f=lambda a:np.stack([np.interp(q,a[:,2],a[:,0]),np.interp(q,a[:,2],a[:,1])],1)
    a,b=f(l),f(d); best=[]
    for name,M,S in(('main B, far A',B,A),('main A, far B',A,B)):
        Ms=M; res=[]
        for s in np.linspace(0,1,9):
            ey=a+(b-a)*s
            for k,e in enumerate(ey):
                dm=Ms-e; rm=np.hypot(*dm.T); sel=(rm<6)&(rm>3.5)
                if not sel.any(): continue
                am=np.arctan2(dm[sel,0],dm[sel,1]); ds=S-e; rs=np.hypot(*ds.T); o=np.argsort(rs)[::3]; o=o[rs[o]<25]
                if not len(o): continue
                as_=np.arctan2(ds[o,0],ds[o,1])
                # nearest S with some main angle within [12,27] deg
                D=np.abs((as_[:,None]-am[None,::7]+np.pi)%(2*np.pi)-np.pi); ok=((D>np.radians(12))&(D<np.radians(27))).any(1)
                if ok.any(): i=np.argmax(ok); res.append((rs[o][i],q[k],s,*e,*S[o][i]))
        res.sort(); print(name); [print('  ',[round(v,2) for v in r]) for r in res[:400:40]]
def cl(a):
    o=[a[0]]
    for r in a[1:]:
        if 0<=r[2]-o[-1][2]<.1 and np.hypot(r[0]-o[-1][0],r[1]-o[-1][1])<3: o.append(r)
    return np.array(o)
E={t:cl(E[t]) for t in E}
