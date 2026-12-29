from S import *
L=np.linspace(0,1,21)
a=tab('rail_RR.p'); _,i=np.unique(a[:,0],return_index=True); a=a[i]; tq=lambda q: np.interp(q,a[:,0],a[:,3])
q1=np.interp(L,[0,1],[3.9707,3.9649]); q2=np.interp(L,[0,1],[4.0765,4.1323]); 
S3=np.array([3587.8,2688.8]); q3=[]
for S_,off,q0_ in((S3,.0,4.2836),(np.array([2985.,2507.]),0,4.0765)):
    r=[]
    for l in L:
        X=RT[:,0]+(RT[:,2]-RT[:,0])*l; Z=RT[:,1]+(RT[:,3]-RT[:,1])*l; r.append(qq[np.argmax(np.hypot(X-S_[0],Z-S_[1])<965)])
    r=np.array(r); r+=q0_-r[0]; print(r.round(4)); q3.append(r)
q3,q2=q3
def st(qa,la,qb,lb):
    D=(tq(qb)-tq(qa))*1.25
    if D<=0: return 0.
    d=abs(la-lb); k=D/1.25
    for _ in range(25): s=min(1,d/(.005*k)); k=max(D/(1+.25*math.sqrt(1-s*s)),d/.005)
    return k
S12=np.array([min(st(q1[c],L[c],q2[b],L[b]) for c in range(21)) for b in range(21)])
S23=np.array([[st(q2[b],L[b],q3[c],L[c]) for c in range(21)] for b in range(21)])
qs=4.3+.0005*np.arange(1301)
A=np.zeros((261,21,21))
for i in range(261):
    for l in range(21):
        for c in range(21): A[i,l,c]=st(q3[c],L[c],qs[i*5],L[l])
print(S12.round(),S23[::5,::5].round()); pickle.dump((S12.copy(),S23.copy(),A.copy()),open('s/K4.p','wb'))
