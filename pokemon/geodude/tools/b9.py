from b5 import *
k,X,Y=map(int,sys.argv[1:4]); P0=pickle.load(open('/srv/bz/j/b52.p','rb'))[1]; v=pickle.load(open('/srv/bz/j/b7%d.p'%k,'rb'))[0][0]
e=Biz('b9%d'%k,secs=130); e.step(); t0=time.time(); out=[]; rnd=random.Random(int(sys.argv[4])+k)
def split(T,n,m):
    w=[m*.4,m*.7,m,m*1.25,m*1.25,m*1.05,m*.75,m*.5][:n]; s=sum(w); q=[max(9,round(T*a/s)) for a in w]; 
    while sum(q)!=T:
        i=rnd.randrange(1,n); d=1 if sum(q)<T else -1
        if q[i]+d>=9: q[i]+=d
    return q
while time.time()-t0<float(sys.argv[5]):
    a=split(X,8,1); b=split(Y,min(7,Y//10),1); b=b+[0]*(8-len(b)) if rnd.random()<.5 else [0]*(8-len(b))+b
    n=[(-p,q) for p,q in zip(a,b)]; L,ph,lg=branch(e,'R%d'%k,P0,dict(v,z0=20,nud=n)); p=photo_info(ph); out.append((n,p,lg))
pickle.dump(out,open('/srv/bz/j/b9%d.p'%k,'wb')); e.close(); print(k,len(out),out[0][0],{(round(o[1]['yaw'],5),round(o[1]['pit'],5)) for o in out})
