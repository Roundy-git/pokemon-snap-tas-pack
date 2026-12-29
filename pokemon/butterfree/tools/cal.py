from fast import *
pop=pickle.load(open('f1.p','rb'))[:10]+pickle.load(open('f4.p','rb'))[:8]; random.seed(5)
gs=[]
for a in(0,1):
    for t in range(0,100,4):
        for p in random.sample(pop,6):
            h=dict(p[2]); q,l,_,_=h['A']; h['A']=(q,l,a,t+.5); m=aim(h); h['yaw'],h['pit']=m[0]; h['B']=(.05,0,0,0.); h['C']=(.3,0,0,0.); gs.append((a,t,h))
r=oracle.prun([photo(g[2]) for g in gs]); K={}
for (a,t,h),x in zip(gs,r):
    f=fast(h)[2][0]; 
    if x['tot'][0]>0: K.setdefault((a,t),[]).append((x['px'][0],int(f[2])))
for a in(0,1): print(a,[(t,round(np.mean([u/max(v,1) for u,v in K[(a,t)]]),2),round(np.std([u/max(v,1) for u,v in K[(a,t)]]),2)) for t in range(0,100,4) if (a,t) in K])
pickle.dump(K,open('K.p','wb'))
