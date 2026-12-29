from b5 import *
D=sum([pickle.load(open('/srv/bz/j/%s%d.p'%(sys.argv[3],k),'rb')) for k in range(4)],[])
def edit(i,X,Y,seed=0):
    lg=list(D[i][2]); n=[j for j,l in enumerate(lg) if 'A' in l[0]][0]; r=random.Random(seed*7+1)
    def app(ax,T):  # add T units on axis among entries with |v|>=9, keep >=9
        c=[j for j in range(n-22,n-1) if abs(lg[j][ax])>=9]; k=0
        while T and k<5000:
            k+=1; j=r.choice(c); v=lg[j][ax]; d=1 if T>0 else -1
            if abs(T)>=9 and v*d<0 and abs(v)==9: nv=0
            elif abs(v+d)>=9 and (v+d)*v>0 and abs(v+d)<=16+8*(ax==2): nv=v+d
            else: continue
            T-=nv-v; l=list(lg[j]); l[ax]=nv; lg[j]=tuple(l); 
            if nv==0 and ax==1 and j in c: c.remove(j)
        return T
    a=app(1,-X); b=app(2,Y); return lg,(a,b)
if __name__=='__main__':
    k=int(sys.argv[1]); e=Biz('c1%d'%k,secs=100); e.step(); out=[]
    t0=time.time()
    for i,X,Y,s in eval(sys.argv[2]):
        if time.time()-t0>62: break
        lg,q=edit(i,X,Y,s); e.load('/srv/bz/w/S2.State'); e.c={}; e.log=[]
        for l in lg: e.step(*l)
        p=photo_info(e.rd(0x800B0598,0x3a0*3)); o=D[i][1]; out.append((p,lg)); print(i,X,Y,s,q,[round(a-b,3) for a,b in zip(p['E'],o['E'])],round((p['yaw']-o['yaw'])/.0003136,2),round((p['pit']-o['pit'])/.0001875,2),flush=True)
    pickle.dump(out,open('/srv/bz/j/c1%d.p'%k,'wb')); e.close()
