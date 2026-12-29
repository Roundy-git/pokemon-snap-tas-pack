from dr import *
import multiprocessing as mp
Ms={0:(-5257.6,-384.9),1:(-5261.,-390.7),2:(-5255.5,-393.8)}
FR={3274:([-5322.02,-84.39,-681.81],55.5,24.0),3276:([-5318.22,-84.14,-678.99],56.5,24.8),3278:([-5314.41,-83.94,-676.17],57.5,25.6)}
ki=lambda a,t:min(range(RG[a][0],RG[a][1]+1),key=lambda i:abs(KEY[i][1]-t))
def go(a):
    m,T=a; E,tm,tf=FR[T]; r=[]
    if m==2: E=[E[0]+.6,E[1],E[2]+.44]
    s0,s1=ki(0,tm),ki(2,tf); D=(Ms[m][0],-189.,Ms[m][1],math.radians(238))
    for y in np.arange(-.3,.02,.01):
        for p in np.arange(-.16,.26,.01):
            v,q,w=sc(E,y,p,D,math.radians(261),s0,s1); r.append((v,q,y,p))
    r.sort(key=lambda z:-z[0])
    for v,q,y0,p0 in r[:6]:
        for y in np.arange(-.008,.009,.002):
            for p in np.arange(-.008,.009,.002):
                v,q,w=sc(E,y0+y,p0+p,D,math.radians(261),s0,s1); r.append((v,q,y0+y,p0+p))
    r.sort(key=lambda z:-z[0]); return a,(E,D,s0,s1),r[:200]
if __name__=='__main__':
    R=mp.Pool(4).map(go,[(m,T) for m in Ms for T in FR]); pickle.dump(R,open('ai.p','wb'))
    for a,_,r in R: print(a,[(round(v),int(q),round(y,3),round(p,3)) for v,q,y,p in r[:3]],'n>=4790',sum(x[0]>=4790 for x in r))
    ph=[];K=[]
    for a,(E,D,s0,s1),r in R:
        for v,q,y,p in r[:4]: ph.append(photo(E,y,p,D,math.radians(261),s0,s1)); K.append((a,round(v),round(y,3),round(p,3)))
    for k,x in zip(K,prun(ph,n=3)): print(k,x['score'],x['same'],x['clr'][1])
