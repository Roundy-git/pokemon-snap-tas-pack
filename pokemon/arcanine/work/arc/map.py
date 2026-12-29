from ab import *
co=course('volcano'); E=co.road(5,lines=5,every=6); np.save('road5.npy',E)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
X=np.arange(-2200,2200,20.); Z=np.arange(-3000,2600,20.); XX,ZZ=np.meshgrid(X,Z); h,t=gnd(np.c_[XX.ravel(),ZZ.ravel()]); u,c=np.unique(t,return_counts=True)
print([(hex(a),int(b),hex(a) in map(hex,BAD),float(h[t==a].min()),float(h[t==a].max())) for a,b in zip(u,c)])
bad=np.isin(t,list(BAD)).reshape(XX.shape); H=h.reshape(XX.shape); f,a=plt.subplots(figsize=(9,11)); H2=np.where(bad,np.nan,np.clip(H,0,900)); im=a.pcolormesh(X,Z,H2,cmap='viridis'); plt.colorbar(im)
a.contour(X,Z,H,levels=[100,200,250,290,299,301,310,350,400,500],colors='k',linewidths=.4)
for y in sorted(set(np.round(E[:,4],2))):
    q=E[np.abs(E[:,4]-y)<.01]; a.scatter(q[:,0],q[:,2],s=2)
q=E[np.abs(E[:,4]-1)<.01]
for i in range(0,len(q),8): a.annotate('%.2f/%d'%(q[i,3],q[i,1]),(q[i,0],q[i,2]),fontsize=7)
for x,z in((-1030.15,-684.8),(-566.96,-2082.15),(-1103.48,-1347.68)): a.plot(x,z,'m*',ms=12)
for x,z in((-252,-402),(-230,-698),(-547,-394)): a.plot(x,z,'ro')
a.plot(192,67,'r^'); a.set_aspect('equal'); a.invert_xaxis(); plt.savefig('map.png',dpi=75)
