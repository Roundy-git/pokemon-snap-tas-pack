from ag import *
import glob,random,time
def val(a):
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    if a['score']<3500: return a['score']
    s=sorted([1000*f(c)*min(1,c/t) if t>0 else 0 for c,t in zip(a['clr'][:4],a['tot'][:4])]); return 2000+2*s[-1]+sum(s[:-1])
def opt(items,gens=3,n=1300):
    """items: {name: photo}; joint adaptive aim search. returns {name: sorted [(score,val,yaw,pit)]}"""
    R={k:[] for k in items}; ks=list(items)
    for g in range(gens):
        J=[]
        if g==0:
            per=n//len(ks)
            for k in ks:
                my=next(getpk(items[k],i)[2] for i in range(12) if abs(getpk(items[k],i)[1]-903.2)<1); E=struct.unpack('>3f',items[k][8:20]); p0=math.atan2(my+68-E[1]+5,903-E[0])
                J+=[(k,random.uniform(1.685,1.73),p0+random.uniform(-.09,.09)) for _ in range(per)]
        else:
            w=sorted(ks,key=lambda k:-R[k][0][1])
            for _ in range(n):
                k=w[min(len(w)-1,int(random.expovariate(.5 if g>1 else .3)))]; s,v,y,p=R[k][min(len(R[k])-1,int(random.expovariate(.25)))][:4]; J.append((k,y+random.gauss(0,.004/g),p+random.gauss(0,.006/g)))
        r=prun([aimed(items[k],y,p) for k,y,p in J])
        for (k,y,p),a in zip(J,r): R[k].append((a['score'],val(a),y,p,a['same'],a['clr'][:4]))
        for k in ks: R[k].sort(key=lambda x:-x[1])
    return R
if __name__=='__main__':
    I={}
    for f in sys.argv[2:]:
        for o in pickle.load(open(f,'rb')): I[f[:-2]+':'+str(o[0])]=o[2][-1]
    t=time.time(); R=opt(I); pickle.dump(R,open(sys.argv[1],'wb'))
    for k in sorted(R,key=lambda k:-max(x[0] for x in R[k])):
        b=max(R[k]); print(k,b[0],round(b[1]),round(b[2],4),round(b[3],4),b[4],b[5],'n4640+',sum(x[0]>=4640 for x in R[k]),'of',len(R[k]))
    print(time.time()-t)
