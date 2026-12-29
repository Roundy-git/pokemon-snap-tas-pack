from nav2 import *
import pickle
def table(E,cv=(0,0,0),S=(),yaws=None,pits=None,tmax=170):
    R=[]
    for y in yaws:
        for p in pits:
            r,o,h,f=fly(E,vel(E,y,p,cv),0,S)
            if h<0 and 0<r<tmax: R.append((y,p,r,o[0],o[1],o[2],float(okp(o[0],o[2]))))
    return np.array(R)
if __name__=='__main__':
    E=[-6448.71,227.56,1227.66]; t=time.time(); T=table(E,S=EG,yaws=np.arange(-2.6,.1,.015),pits=np.arange(-.7,.62,.015)); print(len(T),time.time()-t); np.save('tab_egg.npy',T)
    k=T[T[:,6]>0]; print(len(k)); 
    H_,_,_=np.histogram2d(k[:,3],k[:,5],bins=[np.arange(-8800,-5900,100),np.arange(600,3300,100)]); 
    print('      x '+' '.join('%4d'%(x//10) for x in np.arange(-8800,-5900,100)))
    for j in range(H_.shape[1]): print('z%5d '%(600+100*j),' '.join('%4d'%v if v else '   .' for v in H_[:,j]))
