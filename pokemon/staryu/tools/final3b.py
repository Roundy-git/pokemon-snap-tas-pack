from final2b import *
import time
X.psrch3.argtypes=[ct.POINTER(CC)]+[ct.c_float]*4+[ct.c_int,ct.c_double,ct.c_int,ct.c_int,ct.c_int,ct.c_double,ct.c_double]+[ct.c_int]*3+[ct.POINTER(ct.c_int)]
def ps3(a):
    D,sp,b_,n0,n1,seed,secs=a; o=(ct.c_int*40000)(); X.setpw(1.5); n=X.psrch3(ct.byref(load(D)),D['sm'],D['sm'],D['sR'],D['lat'],seed,secs,b_,sp[1],sp[2],sp[0],2e-5,n0,n1,4000,o)
    return [(o[10*i],tuple((o[10*i+2+2*q],o[10*i+3+2*q]) for q in range(o[10*i+1]) if o[10*i+3+2*q]>o[10*i+2+2*q])) for i in range(n)]
def ev3(a):
    D,b_,sp,n,iv,quick=a; R=None
    for L2 in ((90,) if quick else range(90,200,8)):
        r=plan(D,n,iv,sp,b_,L2)
        if r is None: return None
        E,st_,phi,info=r; q=best(E,st_,45 if quick else 90,main=2)
        if R is None or q[0]>R[0]: R=(q[0],b_,sp[0],sp[1],n,iv,L2,phi,q[1],q[2],q[3][1],q[3][2][:,3].tolist(),[(x[6],round(x[7]),round(x[3]%6.283,2),round(x[5],1)) for x in st_],E,st_,info)
    return R
def show(x): print('%.0f n%d %s L2 %d phi%.2f view %.2f %.2f main%d clr%s'%(x[0],x[4],x[5],x[6],x[7],x[8]%6.283,x[9],x[10]+1,x[11]),x[12],{k:v for k,v in x[15].items()},flush=True)
if __name__=='__main__':
    tag=sys.argv[1]; D=pickle.load(open('D_%s.p'%tag,'rb')); b_,m,j,n0,n1=int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); secs=float(sys.argv[7]); sd=int(sys.argv[8]) if len(sys.argv)>8 else 0; sp=getspot(b_,m,j); t=time.time()
    with mp.Pool(4) as p:
        H=list(set(sum(p.map(ps3,[(D,sp,b_,n0,n1,s+1+sd,secs) for s in range(4)],1),[]))); print(tag,b_,m,'hits',len(H),round(time.time()-t),'s',flush=True)
        r=[x for x in p.map(ev3,[(D,b_,sp,n,iv,1) for n,iv in H],8) if x]; r.sort(key=lambda x:-x[0]); print('valid',len(r),round(time.time()-t),[round(x[0]) for x in r[:5]],flush=True)
        r=[x for x in p.map(ev3,[(D,b_,sp,x[4],x[5],0) for x in r[:60]],1) if x]; r.sort(key=lambda x:-x[0]); print(round(time.time()-t),'s'); pickle.dump(r,open('G_%s_%s.p'%(tag,m),'wb'))
        for x in r[:8]: show(x)
