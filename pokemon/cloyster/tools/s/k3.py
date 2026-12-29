from S import *
S3=np.array([3587.8,2688.8]); L=np.linspace(0,1,21); tq=RT[:,4]
q3=[]
for l in L:
    X=RT[:,0]+(RT[:,2]-RT[:,0])*l; Z=RT[:,1]+(RT[:,3]-RT[:,1])*l; q3.append(qq[np.argmax(np.hypot(X-S3[0],Z-S3[1])<965)]-.0044)
print('trigger',np.round(q3,4))
qs=4.3+.0005*np.arange(1301); T3=np.interp(q3,qq,tq); K=np.zeros((len(qs),21))
for i,q in enumerate(qs):
    t=np.interp(q,qq,tq)
    for a,l in enumerate(L):
        b=1e9
        for c in range(21):
            D=(t-T3[c])*1.25
            if D<0: D=0
            d=abs(L[c]-l); k=D/1.25
            for _ in range(12):
                s=min(1,d/(.005*max(k,1))); k2=max(D/(1+.25*math.sqrt(1-s*s)),d/.005); k=k2
            b=min(b,k)
        K[i,a]=b
K=K.copy(); pickle.dump(K,open('s/K3.p','wb')); print(K[::100,::5].round())
