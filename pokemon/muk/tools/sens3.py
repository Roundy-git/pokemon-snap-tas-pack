from sens2 import *
def h(j):
    x,z=j; L.setfix(7); best=(-1,)
    for yaw in (0.,3.):
        q=BB[3].copy(); q[5:9]=[500.,-4250.,0.,5]; q[9:13]=[400.,-2660.,0.,5]; q[13:17]=[x,z,yaw,60+20]; xx=(ct.c_double*1)(); L.anneal(2,q.ctypes.data_as(dp),7,fidx(1.25),fidx(1.5),2500,1,1,xx)
        if xx[0]>best[0]: best=(xx[0],q)
    return j,best[0],best[1]
if __name__=='__main__':
    t=time.time(); iz,ix=np.nonzero(r[2]); J=[(float(x),float(z)) for x,z in zip(X0+10*ix,Z0+10*iz) if x%80==0 and z%60==0 and z<-780]; print(len(J),flush=True)
    with Pool(2) as p: O=p.map(h,J,chunksize=1)
    print(time.time()-t); d={j:x for j,x,q in O}; X=sorted({k[0] for k in d}); Z=sorted({k[1] for k in d},reverse=True); print('       '+' '.join('%5d'%x for x in X))
    for z in Z: print('%6d '%z+' '.join('%5s'%(int(d[(x,z)]) if (x,z) in d else '') for x in X))
    for j,x,q in O:
        if x>4500: print(j,x,'p%.3f'%RK[int(q[0])],eye(q).round())
