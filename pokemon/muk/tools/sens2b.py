from ms import *; import time; from multiprocessing import Pool
R=pickle.load(open('ceil3.p','rb')); BB=max([r for r in R if r[2][0]==2],key=lambda r:r[0])
def f(j):
    g1,x,z=j; L.setfix(3); best=(-1,)
    for s in(1,2):
        q=BB[3].copy(); q[5:9]=[*g1,0.,5]; q[9:13]=[x,z,0.,5]; xx=(ct.c_double*1)(); L.anneal(2,q.ctypes.data_as(dp),7,fidx(1.32),fidx(1.41),3500,s,1,xx)
        if xx[0]>best[0]: best=(xx[0],q)
    return j,best[0],best[1]
if __name__=='__main__':
    t=time.time(); J=[]; iz,ix=np.nonzero(r[1])
    for g1 in((500.,-4250.),):
        for x,z in zip(X0+10*ix,Z0+10*iz):
            if x%80==60 and z%80==0 and 480<x<900 and z<-2550: J.append((g1,float(x),float(z)))
    print(len(J),flush=True)
    with Pool(3) as p: O=p.map(f,J,chunksize=1)
    print(time.time()-t); pickle.dump(O,open('sens2b.p','wb')); d={(j[1],j[2]):x for j,x,q in O}; X=sorted({k[0] for k in d}); Z=sorted({k[1] for k in d},reverse=True)
    print('       '+' '.join('%5d'%x for x in X))
    for z in Z: print('%6d '%z+' '.join('%5s'%(int(d[(x,z)]) if (x,z) in d else '') for x in X))
