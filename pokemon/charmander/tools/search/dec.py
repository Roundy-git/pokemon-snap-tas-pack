from refine import *
def deci(m,g):
    v=m.reshape(-1,3); k=np.round(v/g).astype(int); u,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); c=np.stack([np.bincount(inv,v[:,i])/np.bincount(inv) for i in range(3)],1); t=inv.reshape(-1,3); ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]
    # drop duplicate tris
    _,i=np.unique(np.sort(t,1),axis=0,return_index=True); return c[t[i]].astype('f4')
def load(L,g):
    n=0
    for i,k in enumerate(KEY): m=deci(D[k],g).copy(); keep.append(m); L.setm(i,m.ctypes.data_as(fp),len(m)); L.mk(i,m.ctypes.data_as(fp),len(m)); n+=len(m)
    return n/len(KEY)
if __name__=='__main__':
    R=[]
    for f in('b2.p','rs3.p','ga1.p','rf.p'): R+=pickle.load(open(f,'rb'))
    rng=np.random.default_rng(1); rng.shuffle(R); X=[(eye_p(b[2][1]),b[2][3]) for b in R[:300]]; V=np.array([b[0] for b in R[:300]])
    for g in(1,8,12,16,20,26):
        for ter in(1,0):
            n=load(PC,g); 
            if ter: PC.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub))
            else: PC.sett(T.ctypes.data_as(fp),0,TC.ctypes.data_as(ub))
            t=time.time(); q=np.array([panoc(*x) for x in X]); print(g,'terrain',ter,'tris %d'%n,'corr %.3f sd %.0f mean %.0f'%(np.corrcoef(q,V)[0,1],(q-V).std(),(q-V).mean()),'%.0fus'%((time.time()-t)/300*1e6),flush=True)
