from dl3 import *; from scipy.ndimage import gaussian_filter as gf; import time
if __name__=='__main__':
    t0=time.time(); n=0; Y=np.arange(-.03,.0301,.002)+.107; P=np.arange(-.012,.0361,.002); out={}
    J=[];K=[]
    for t in(4.2,4.8,5.4):
        s=ST.index((3,t))
        for m in(3.518,3.5221,3.526):
            E=eye(m,0); D=math.atan2(DG[1][0]-E[0],DG[1][2]-E[2]); K.append((t,m)); J+=[photo(1,s,[m,0,D+y,p]) for y in Y for p in P]
    r=prun(J,n=3); sc=np.array([z['score'] for z in r]).reshape(len(K),len(Y),len(P)); pickle.dump((K,Y,P,sc),open('h1.p','wb')); print(len(J),round(time.time()-t0))
    for k,a in zip(K,sc):
        for sg in(.002,.004):
            f=lambda T:gf((a>=T).astype(float),sg/.002,mode='nearest'); q=f(3900); i=np.unravel_index(q.argmax(),q.shape); q8=f(3880); i8=np.unravel_index(q8.argmax(),q8.shape); print(k,sg,'max',a.max(),'3920+ %.2f'%f(3920).max(),'3900+ %.2f'%q.max(),(round(Y[i[0]],3),round(P[i[1]],3)),'3880+ %.2f'%q8.max(),'3860+ %.2f'%f(3860).max())
