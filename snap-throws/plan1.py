from sprall import *
from gm import ground
def land(E,v,slide=True):
    x=list(E); v=list(v); n=0
    while n<600:
        v[1]-=.62; x=[x[i]+v[i]*.5 for i in range(3)]; n+=1
        g=ground(x[0],x[2])
        if g is None: return None
        if x[1]<g[0]: return x[0],x[2],n,g[1]
    return None
SP={}
for j in (1,2): SP[j]=[r for r in spots(BLK,j)[0] if r['lv']<=4 and MLO<=r['m']<=MHI]
# both-line position (pos on step k, cp .5): need line positions
def lpos(j,m):
    p=B[BLK]; ma=W(W(W(p+4))+0x18); q=W(ma+4*j); D=W(q+4); K=pmap(q); par=float(np.interp(m*100,[k[0] for k in K],[k[1] for k in K])); w0=[F(W(p+4)+4+4*i)*100 for i in range(3)]
    return [a+b for a,b in zip(ev(D,par,1),w0)]
SCL=F(W(W(B[BLK]+0x18)+4)+0x40)   # speed factor of this track section (River 1, Volcano 2.63)
STEP=.000625*SCL
def snap(r,cp=.5):
    wt=(1-cp) if r['j']==1 else cp; m=r['m']; P=[lpos(1,m)[i]*(1-cp)+lpos(2,m)[i]*cp for i in range(3)]; Q=[lpos(1,m+STEP)[i]*(1-cp)+lpos(2,m+STEP)[i]*cp for i in range(3)]
    PV=[Q[i]-P[i]-r['J'][i]*wt for i in range(3)]; E=[P[0]+r['J'][0]*wt,P[1]+100+r['J'][1]*wt,P[2]+r['J'][2]*wt]
    return E,Q,PV
def aim(E,PV,T):
    best=[]
    for hi in (0,1):
        y=math.atan2(T[0]-E[0],T[1]-E[2]); p=.4 if not hi else .85; ok=0
        for it in range(40):
            f=lambda y,p: land(E,[50*math.cos(p)*math.sin(y)+PV[0],50*math.sin(p)+PV[1],50*math.cos(p)*math.cos(y)+PV[2]])
            a=f(y,p)
            if a is None: break
            e=(a[0]-T[0],a[1]-T[1])
            if math.hypot(*e)<15: ok=1; break
            h=.02; b=f(y+h,p); c=f(y,p+h)
            if b is None or c is None: break
            A=np.array([[(b[0]-a[0])/h,(c[0]-a[0])/h],[(b[1]-a[1])/h,(c[1]-a[1])/h]])
            try: d=np.linalg.solve(A+np.eye(2)*1e-3,-np.array(e))
            except Exception: break
            n=max(1,abs(d).max()/.15); y+=d[0]/n; p+=d[1]/n; p=max(-.6,min(1.2,p))
        if ok: best.append((round(p,3),round(y,3),a[2]))
    return best
