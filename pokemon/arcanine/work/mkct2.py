import pickle,math,collections,numpy as np
R=pickle.load(open('/srv/arc/icyrec.p','rb')); K={0x801a4e60:7,0x8019e850:3}; LN=[135,135,40,20,40,90,55,85]
A=np.zeros((8,1411,3),'<f4'); A[:]=(0,84.3,7.1); D=collections.defaultdict(lambda:collections.defaultdict(list)); C=collections.defaultdict(list)
for i,c in R:
    for m in c.get('mons',[]):
        v=[m['cx'][k]-m['loc'][k] for k in range(3)]; s,q=math.sin(m['yaw']),math.cos(m['yaw']); o=(v[0]*q-v[2]*s,v[1],v[0]*s+v[2]*q)
        if max(map(abs,o))>800: continue
        a=K.get(m['an'],0); (D[a][round(m['at'],2)] if a else C[0]).append(o)
print(np.median(C[0],0)); A[:]=np.median(C[0],0)
for a,d in D.items():
    T=sorted(t for t in d if t>=0); V=np.array([np.median(d[t],0) for t in T]); x=np.arange(1411)/10
    for k in range(3): A[a,:,k]=np.interp(x,T,V[:,k])
    print(a,len(T),[(t,*np.round(v,1)) for t,v in zip(T,V)][::3])
A.tofile('/srv/ga/ct.bin')
P=[(0,98.3,7.1),(.7,100.4,7.2),(1.25,104.5,8.0),(1.75,109.5,8.7),(2.45,117.7,9.9),(3.5,130,11.9),(4.15,136.1,13.1),(5.05,140.4,14.5),(5.85,139.6,15.4),(6.55,136.5,16.3),(7.35,131.3,17.2),(7.95,126.8,17.8),(9.05,119,18.8),(9.75,115.5,19.4),(10.75,113.1,20.1),(11.8,112.5,21),(12.45,112.7,21.5),(13.15,113,21.8),(14.25,113,21.8),(14.65,112.7,21.5),(15.05,112.2,21.1),(15.75,110.6,19.6),(16.35,108.6,17.7),(17.0,106.2,15.3),(17.7,103.5,12.6),(18.35,101.3,10.3),(19.15,99.2,8.1),(20,98.3,7.1)]
P=np.array(P); x=np.arange(1411)/10; A[3,:,0]=0; A[3,:,1]=np.interp(x,P[:,0],P[:,1]); A[3,:,2]=np.interp(x,P[:,0],P[:,2])
d=D[7]; T=sorted(t for t in d if t>=0); V=np.array([np.max([v[2] for v in d[t]]) for t in T]); A[7,:,0]=0
A.tofile('/srv/ga/ct.bin')
