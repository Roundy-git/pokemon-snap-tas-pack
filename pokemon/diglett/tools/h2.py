from dl3 import *; from scipy.ndimage import gaussian_filter as gf
if __name__=='__main__':
    Y=np.arange(.093,.1391,.002); P=np.arange(.008,.0301,.002); J=[];K=[]
    for t in(4.8,5.4):
        s=ST.index((3,t))
        for m in np.arange(3.520,3.5251,.0005):
            E=eye(m,0); D=math.atan2(DG[1][0]-E[0],DG[1][2]-E[2]); K.append((t,round(m,4),round(E[0],1))); J+=[photo(1,s,[m,0,D+y,p]) for y in Y for p in P]
    r=prun(J,n=3); sc=np.array([z['score'] for z in r]).reshape(len(K),len(Y),len(P))
    for k,a in zip(K,sc):
        f=lambda T:gf((a>=T).astype(float),1,mode='nearest').max(); print(k,a.max(),*['%d+ %.2f'%(T,f(T)) for T in(3920,3900,3880,3860)])
