import pickle,numpy as np
RL={k:pickle.load(open('/tmp/sy/rail%d.p'%i,'rb')) for i,k in ((0,0.),(1,1.),(2,.5))}
A,Bk=0x800f5a94,0x800f5ab0
def loops():
    L=[{},{}]
    for R,S in RL.values():
        for st,b,o in S:
            if b!=A: continue
            for p,y,pp in o:
                i=0 if p[0]<1500 else 1
                if p[1]>200 and pp>0 and pp<1: L[i][round(pp,5)]=(*p,y%(2*np.pi))
    return [np.array([(k,*v) for k,v in sorted(l.items())]) for l in L]
LP=loops()
# shift from frame A to B using scyther 1? use both objects before/after block change
def shift():
    R,S=RL[.5]
    for a,b in zip(S,S[1:]):
        if a[1]==A and b[1]==Bk: return np.array(b[2][-1][0])-np.array(a[2][-1][0]),a[2],b[2]
def rail(lat):
    R,_=RL[lat]; a=np.array([(c+(0 if b==A else 1),*m) for b,c,l,m in R if b in(A,Bk) and abs(l-lat)<.02]); u=np.r_[True,np.diff(a[:,0])>1e-6]; return a[u]
SH=shift()[0]; 
RR={k:rail(k) for k in RL}
def eye(m,lat):
    g=lambda k:np.array([np.interp(m,RR[k][:,0],RR[k][:,i]-(SH[i-1] if m>=1 else 0)) for i in(1,2,3)])
    return g(0.)+(g(.5)-g(0.))*2*lat if lat<=.5 else g(.5)+(g(1.)-g(.5))*(2*lat-1)
if __name__=='__main__':
    print(shift()); print([l.shape for l in LP]); print(LP[0][::150].round(3).tolist()); print(LP[1][::150].round(3).tolist())
    for k in RR: print(k,RR[k].shape,RR[k][0],RR[k][-1])
    for m in np.arange(.5,1.42,.04): print(round(m,2),[eye(m,l).round(0).tolist() for l in(0,.5,1)])
    for i in(0,1):
        for h in (151,116):
            r=[]
            for m in np.arange(.51,1.40,.01):
                for l in(0,.5,1):
                    e=eye(m,l); d=np.linalg.norm(LP[i][:,1:4]+[0,h+95,0]-e,axis=1); j=d.argmin(); r.append((d[j].round(),round(m,2),l,LP[i][j,0].round(3)))
            print(i,h,sorted(r)[:6])
