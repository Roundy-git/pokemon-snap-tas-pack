from hv0 import *
k=int(sys.argv[1]); X=list(range(780,1101,40)); Z=list(range(1260,1501,48)); Y=[i*math.pi/6 for i in range(12)]; J=[];K=[]
for x in X[k::3]:
    for z in Z:
        for y in Y:
            for t in (4,18):
                r=setpk(an(rec,2,0,float(t)),2,x=x-500.,z=z-4000.,yaw=y)
                for j,(yy,q) in enumerate(A[:1]+A[1:4]+A[5:]): J.append(reaim(r,yy,q)); K.append((x,z,round(y,3),t))
T0=time.time(); R=prun(J,n=1); B={}
for kk,z in zip(K,R): B[kk]=max(B.get(kk,0),z['score'])
pickle.dump(B,open('f2b_%d.p'%k,'wb')); print(len(J),'%.0fs'%(time.time()-T0))
