from final3b import *
def ev4(a):
    D,b_,sp,n,iv,ops,nit=a; R=None
    for L2,x1 in ops:
        r=plan(D,n,iv,sp,b_,L2,extra1=x1)
        if r is None: 
            if x1==0: return None
            continue
        E,st_,phi,info=r; q=best(E,st_,nit,main=2)
        if R is None or q[0]>R[0]: R=(q[0],b_,sp[0],sp[1],n,iv,L2,phi,q[1],q[2],q[3][1],q[3][2][:,3].tolist(),[(x[6],round(x[7]),round(x[3]%6.283,2),round(x[5],1)) for x in st_],E,st_,info,x1)
    return R
def show(x): print('%.0f n%d %s L2 %d x%d phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[16],x[7],x[8]%6.283,x[9],x[10]+1,x[11]),x[12],{k:v for k,v in x[15].items() if k in (1,2)},flush=True)
if __name__=='__main__':
    tag=sys.argv[1]; D=pickle.load(open('D_%s.p'%tag,'rb')); b_,m,j,n0,n1=int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); secs=float(sys.argv[7]); sd=int(sys.argv[8]); sp=getspot(b_,m,j); t=time.time(); lim=float(sys.argv[9])
    with mp.Pool(4) as p:
        H=list(set(sum(p.map(ps3,[(D,sp,b_,n0,n1,s+1+sd,secs) for s in range(4)],1),[])))
        r=[x for x in p.map(ev4,[(D,b_,sp,n,iv,((100,0),(200,0),(200,25),(150,12)),24) for n,iv in H],8) if x]; r.sort(key=lambda x:-x[0]); print(tag,sd,'hits',len(H),'valid',len(r),round(time.time()-t),[round(x[0]) for x in r[:5]],flush=True)
        ops=[(L,x) for L in range(90,int(sys.argv[10]),8) for x in (0,4,9,14,20,27,35,45)]; out=[]
        for k in range(0,len(r),12):
            if time.time()-t>lim: break
            out+=[x for x in p.map(ev4,[(D,b_,sp,x[4],x[5],ops,26) for x in r[k:k+12]],1) if x]
        out.sort(key=lambda x:-x[0]); print(k,round(time.time()-t),'s'); pickle.dump(out,open('J_%s_%d.p'%(tag,sd),'wb'))
        for x in out[:4]: show(x)
