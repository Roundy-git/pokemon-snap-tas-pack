# exact float32 version of the game's path lookup: where does it stop early and jump?
from pth import *
F=np.float32
def spdf(x,c):
    v=F(F(F(F(c[0]*F(F(F(x*x)*x)*x))+F(c[1]*F(F(x*x)*x)))+F(c[2]*F(x*x)))+F(c[3]*x))+c[4]
    if v<0 and v>F(-.001): v=F(0)
    return F(np.sqrt(v))
def integ(a,b,c):
    st=F(F(b-a)/F(8)); s=F(0); x=F(a+st)
    for i in range(2,9): s=F(s+F((F(4) if i%2==0 else F(2))*spdf(x,c))); x=F(x+st)
    return F(F(F(F(spdf(a,c)+s)+spdf(b,c))*st)/F(3))
def uni(p,par):
    pp=p['ppf']; s=0
    while pp[s+1]<par: s+=1
    tt=F(F(par-pp[s])*F(p['dur'])); lo=F(0);hi=F(1); n=0
    while True:
        n+=1; mid=F(F(lo+hi)*F(.5)); cu=cu2=integ(lo,mid,p['sff'][s])
        if tt<F(cu+F(1e-5)): hi=mid
        else: lo=mid; cu2=cu; tt=F(tt-cu)
        if abs(F(lo-hi))<F(1e-5): break
        if not(tt>F(cu2+F(1e-5)) or tt<F(cu2-F(1e-5))): break
    return s,mid,n
res={}
for k,q in ((1,0x801175a0),(2,0x80117700),(3,0x8011783c)):
    p=load(q); p['ppf']=[F(x) for x in p['pp']]; p['sff']=[[F(x) for x in c] for c in p['sf']]
    st=F(F(F(1)/F(p['dur']))*F(.15)); t=F(0); X=[]; pos=[]; 
    while t<=1:
        s,u,n=uni(p,t); a=u*u;b=a*u;o=1-u; W=(o**3/6,(3*b-6*a+4)/6,(3*(a-b+u)+1)/6,b/6); pos.append(100*sum(W[i]*p['P'][s+i] for i in range(4))); X.append((s,float(u),n)); t=F(t+st)
    pos=np.array(pos); res[k]=pos; n=min(len(pos),len(T[k])); d=np.linalg.norm(pos[:n]-T[k][:n],axis=1); print(k,len(pos),'max dev',d.max(),[(i,round(d[i]),X[i]) for i in np.where(d>12)[0]])
import pickle; pickle.dump(res,open('path32.p','wb'))
