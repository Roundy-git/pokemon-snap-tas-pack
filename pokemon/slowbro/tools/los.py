from geo import *
from scipy.ndimage import map_coordinates as mc
H=h
l,d=E['l'],E['d']; q=np.arange(1.3,4.4,.02)
f=lambda a:np.stack([np.interp(q,a[:,2],a[:,0]),np.interp(q,a[:,2],a[:,1])],1)
a,b=f(l),f(d)
hs=np.arange(.2,2.6,.3)  # heights on the body in world units
def look(e,S,ey=1.15,n=70):
    t=np.linspace(.02,.985,n); X=e[0]+(S[:,0:1]-e[0])*t; Z=e[1]+(S[:,1:2]-e[1])*t
    g=mc(H,[(Z-z0)/st,(X-x0)/st],order=1,mode='nearest'); y0=mc(H,[(S[:,1]-z0)/st,(S[:,0]-x0)/st],order=1)
    v=np.stack([(ey+(y0[:,None]+k-ey)*t>g).all(1) for k in hs],1); return v.mean(1),y0
def thin(R): return R[(np.round(R[:,0]/st).astype(int)%3==0)&(np.round(R[:,1]/st).astype(int)%3==0)]
if __name__=='__main__':
    TA,TB=thin(A),thin(B)
    for name,M,S in(('main B, far A',TB,TA),('main A, far B',TA,TB),('main B',TB,TB[:0])):
        res=[]
        for s in np.linspace(0,1,5):
            for k,e in enumerate(a+(b-a)*s):
                dm=M-e; rm=np.hypot(*dm.T); sel=(rm<5.9)&(rm>4)
                if not sel.any() or not len(S): continue
                am=np.arctan2(dm[sel,0],dm[sel,1]); ds=S-e; rs=np.hypot(*ds.T); o=np.nonzero(rs<17.5)[0]
                if not len(o): continue
                as_=np.arctan2(ds[o,0],ds[o,1]); D=np.abs((as_[:,None]-am[None,::5]+np.pi)%(2*np.pi)-np.pi); ok=((D>np.radians(18))&(D<np.radians(27))).any(1); o=o[ok]
                if not len(o): continue
                v,y=look(e,S[o]); px=128*(16.6/rs[o])**2; bo=v*(200+800*np.minimum((px*v-4)/764,1)); i=bo.argmax()
                res.append((bo[i],v[i],rs[o][i],y[i],q[k],s,*e,*S[o][i]))
        res.sort(reverse=True); print(name,len(res)); [print('  ',[round(float(v),2) for v in r]) for r in res[:60:4]]
