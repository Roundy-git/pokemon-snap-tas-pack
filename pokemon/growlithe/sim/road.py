from base import *
co=course('volcano'); E=co.road(5,lines=5,every=6); print(len(E)); 
for e in E[::max(1,len(E)//5//14)]: print(np.round(e,2))
np.save('road5.npy',E)
