from base import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
X=np.arange(-2200,2200,20.); Z=np.arange(-3000,2600,20.); XX,ZZ=np.meshgrid(X,Z); h,t=gnd(np.c_[XX.ravel(),ZZ.ravel()]); u,c=np.unique(t,return_counts=True)
print([(hex(a),int(b),hex(a) if int(a) in BAD else 'ok',float(h[t==a].min()),float(h[t==a].max())) for a,b in zip(u,c)])
bad=np.isin(t,list(BAD)).reshape(XX.shape); H=h.reshape(XX.shape); f,a=plt.subplots(figsize=(11,13)); H2=np.where(bad,np.nan,np.clip(H,0,1500)); im=a.pcolormesh(X,Z,H2,cmap='viridis'); plt.colorbar(im)
ti=np.searchsorted(u,t).reshape(XX.shape); a.contour(X,Z,ti,levels=np.arange(len(u)),colors='k',linewidths=.4)
E=np.load('road5.npy'); a.scatter(E[:,0],E[:,2],s=2,c='r')
for i in range(0,464,30): a.annotate('%.2f'%E[i,3],(E[i,0],E[i,2]))
for x,z in((-1030.15,-684.8),(-566.96,-2082.15),(-1103.48,-1347.68)): a.plot(x,z,'m*',ms=14); print(x,z,gnd([[x,z]]))
a.set_aspect('equal'); a.invert_xaxis() ; plt.savefig('map.png',dpi=70)
