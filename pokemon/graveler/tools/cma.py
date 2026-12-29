# CMA restarts on the fast scorer. json: tag seed t mode mt cp tw
import sys,json; from gopt import *
np.random.seed(seed+1000); fam=A['mode']; TW=A.get('tw',[0,42])
def dgap(a):  # degrees outside a 1000-point facing window
    a=abs((a+math.pi)%TAU-math.pi); a=math.degrees(a); return 0 if a<14.9 or 90.1<=a<104.9 else min(abs(a-14.9),abs(a-90.1),abs(a-104.9))
def obj(p):
    E=eye(p[0],p[1],p[2]); D=D_of(p); o=feval(E,p[4],p[5],p[6],D); R=score(o,D,p[4]); m,Q=R[2],R[3]
    if not Q[m][3]: return -5000.,0,o
    sm=[1000*x[2]*x[1] for x in Q]; g=dgap(D[m][3]-(p[4]+math.pi)); 
    # vis<.65 for main impossible; keep all smooth
    return 2*(1500+sm[m])+sum(sm)-sm[m]-15*g, R[0], o
SCL=np.array([.03,.03,3.,.12,.03,.03,0,.4,.4,.4])
act=dict(joe=[0,1,2,3,4,5,7],jc=[0,1,2,4,5],ja=[0,1,2,4,5],real=[0,1,2,4,5],sym=[0,1,2,3,4,5,7],free=[0,1,2,3,4,5,7,8,9])[fam]
def one():
    b=None; t=random.randint(*TW); u=random.random()*TAU; k8=random.choice(A.get('ks',[.4,.4,.7,1.1,2.])) 
    for _ in range(60):
        p=rnd(); p[6]=t; p[0]=min(MT[1],max(MT[0],p[0]))
        if fam in('jc','real','ja'): p[7]=(1. if A.get('pj',1) else 5.) if fam=='real' else u; p[8]=k8
        E=eye(p[0],p[1],100); D=D_of(p); m=random.choice(sorted(D,key=lambda d:math.dist(d[:3],E))[:2]); p[4]=math.atan2(m[0]-E[0],m[2]-E[2])+random.uniform(-.12,.12); p[5]=random.uniform(.05,.28)
        p=fix(p); v=obj(p)[0]
        if b is None or v>b[0]: b=(v,p)
    if b[0]<4700: return b[0],0,b[1]
    x0=np.array(b[1],float); n=len(act); m=np.zeros(n); sg=.6; C=np.eye(n); lam=14; mu=7; w=np.log(mu+.5)-np.log(np.arange(1,mu+1)); w/=w.sum(); me=1/(w**2).sum()
    cs=(me+2)/(n+me+5); ds=1+cs; cc=4/(n+4); c1=2/((n+1.3)**2+me); cm=min(1-c1,2*(me-2+1/me)/((n+2)**2+me)); pc=np.zeros(n); ps=np.zeros(n); chi=n**.5*(1-1/(4*n)+1/(21*n*n)); best=(b[0],0,list(b[1]))
    for g in range(A.get('gens',130)):
        B_,Dg=np.linalg.eigh(C)[::-1]; Dg=np.sqrt(np.maximum(Dg,1e-12)) if Dg.ndim==1 else Dg
        if Dg.ndim!=1: B_,Dg=Dg,np.sqrt(np.maximum(B_,1e-12))
        Y=[];V=[]
        for _ in range(lam):
            y=B_@(Dg*np.random.randn(n)); x=x0.copy(); x[act]+=SCL[act]*(m+sg*y); q=fix(list(x)); q[6]=t; v=obj(q); pen=float(np.sum(((x-np.array(q))[act]/SCL[act])**2))*5; Y.append(y); V.append(v[0]-pen)
            if v[0]>best[0]: best=(v[0],v[1],q)
        o=np.argsort(V)[::-1][:mu]; yw=sum(wi*Y[i] for wi,i in zip(w,o)); m=m+sg*yw
        ps=(1-cs)*ps+math.sqrt(cs*(2-cs)*me)*(B_@((B_.T@yw)/Dg)); pc=(1-cc)*pc+math.sqrt(cc*(2-cc)*me)*yw
        C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*sum(wi*np.outer(Y[i],Y[i]) for wi,i in zip(w,o)); sg*=math.exp((cs/ds)*(np.linalg.norm(ps)/chi-1)); sg=min(sg,1.5)
        if sg*Dg.max()<.004: break
        if g==45 and best[0]<A.get('cut',5820): break
    return best
if __name__=='__main__':
    t0=time.time(); R=[]
    while time.time()-t0<TL: R.append(one())
    R.sort(key=lambda r:-r[0]); pickle.dump(R,open(f"/tmp/w/cma_{A['tag']}_{seed}.p",'wb')); print(A['tag'],seed,len(R),[round(r[0]) for r in R[:12]])
    for r in R[:3]: print('  ',round(r[0]),r[1],[round(float(x),4) for x in r[2]],KEYS[r[2][6]][1],obj(r[2])[2][:,3].tolist())
