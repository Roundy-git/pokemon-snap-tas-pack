from fast import *
random.seed(3); gs=[]
while len(gs)<900:
    g=rnd(0); E=eye(g['s'],g['lat']); d=np.linalg.norm(PT['A'].at(g['A'][0])[0]-E)
    if 450<d<900:
        g['yaw'],g['pit']=aim(g)[0]; g['B']=(.02,0,0,0.); g['C']=(.3,0,0,0.); g['_d']=d; gs.append(g)
r=oracle.prun([photo(g) for g in gs]); X=[]
for g,x in zip(gs,r):
    f=fast(g)[2][0]
    if x['px'][0]>20 and f[2]>20: X.append((g['A'][3]%100,g['A'][2],x['px'][0]/f[2],f[2]*g['_d']**2/1e8,f[2]))
X=np.array(X); pickle.dump(X,open('X.p','wb')); print(len(X),X[:,2].mean(),X[:,2].std())
for lo in np.arange(0,4,.3):
    q=(X[:,3]>=lo)&(X[:,3]<lo+.3)
    if q.sum()>3: print(round(lo,1),q.sum(),X[q,2].mean().round(3),X[q,2].std().round(3))
