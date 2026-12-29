from ms import *; import time; from multiprocessing import Pool
R=pickle.load(open('ceil3.p','rb')); BB=max([r for r in R if r[2][0]==2],key=lambda r:r[0])
def f(j):
    i,x,z,yaw,an,s=j; L.setfix(1<<i); q=BB[3].copy(); q[5+4*i:9+4*i]=[x,z,yaw,an]
    best=(-1,)
    for s in(1,2):
        qq=q.copy(); xx=(ct.c_double*1)(); L.anneal(2,qq.ctypes.data_as(dp),15,fidx(1.32),fidx(1.41),4500,s,0,xx)
        if xx[0]>best[0]: best=(xx[0],qq)
    return j,best[0],best[1]
if __name__=='__main__':
    t=time.time(); rng=np.random.default_rng(0); J=[]
    for i,step in((0,240),(1,160),(2,130)):
        iz,ix=np.nonzero(r[i]); 
        for x,z in zip(X0+10*ix,Z0+10*iz):
            if x%step==0 and z%step==0: J.append((i,float(x),float(z),0. if i<2 else 0.,5 if i<2 else 60+21,1))
    print(len(J)); 
    with Pool(4) as p: O=p.map(f,J,chunksize=1)
    print(time.time()-t); pickle.dump(O,open('sens.p','wb'))
    for i in range(3):
        d={(j[1],j[2]):x for j,x,q in O if j[0]==i}; X=sorted({k[0] for k in d}); Z=sorted({k[1] for k in d},reverse=True)
        print('mon',i+1); print('       '+' '.join('%5d'%x for x in X))
        for z in Z: print('%6d '%z+' '.join('%5s'%(int(d[(x,z)]) if (x,z) in d else '') for x in X))
