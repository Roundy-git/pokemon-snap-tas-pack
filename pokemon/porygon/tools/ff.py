from po2 import *
from scipy import ndimage as nd
HW=wide(); ok=HW>-900
lab,n=nd.label(ok)
def at(x,z): 
    i,j=int((x-1700)/4+.5),int((z-1190)/4+.5); return lab[j,i] if 0<=i<400 and 0<=j<400 else None
for nme,x,z in [('P1',1958,1623),('P3',1848,2813),('east1',3074,1649),('east2',3190,1577),('east3',3002,1939),('sw',2517,2660),('tip',2700,1204)]: print(nme,at(x,z),gmap.ground(x,z))
for k in range(1,n+1):
    w=np.argwhere(lab==k)
    if len(w)>100: print(k,len(w),'x',1700+4*w[:,1].min(),1700+4*w[:,1].max(),'z',1190+4*w[:,0].min(),1190+4*w[:,0].max())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.figure(figsize=(9,9)); plt.imshow(np.where(ok,lab%12+1,0),origin='lower',extent=[1700,3300,1190,2790],cmap='tab20')
for c in(0,1): plt.plot(rail[:,c,0],rail[:,c,2])
plt.xlim(1700,3300);plt.ylim(1190,2790);plt.savefig('ff.png',dpi=70)
