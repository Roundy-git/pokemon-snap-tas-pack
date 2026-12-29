from syn import *
L=pickle.load(open('/srv/bz/bfw/ride2.p','rb'))
W={2:(1000,6000),3:(4000,4000),4:(6000,2000),5:(9000,4000)}
T=[]
for r in L:
    if r[1] in W and r[3]: 
        w=W[r[1]]; T.append((r[1],r[2][0],r[3][0]+w[0],r[3][1],r[3][2]+w[1]))
T=[t for i,t in enumerate(T) if i==0 or np.linalg.norm(np.array(t[2:])-T[i-1][2:])>4]
Q=np.arange(0,1,.01); PP={k:[Path(P[k][0],O4).at(q) for q in Q] for k in 'ABC'}
X={k:np.array([p for p,_ in v]) for k,v in PP.items()}; Y={k:np.array([y for _,y in v]) for k,v in PP.items()}
if __name__=='__main__':
    # min cart distance along each path
    TT=np.array([t[2:] for t in T])
    for k in 'ABC':
        d=np.linalg.norm(TT[:,None]-X[k][None],axis=2); i=np.unravel_index(d.argmin(),d.shape); print(k,'closest',d.min().round(),T[i[0]],Q[i[1]])
    R=[]
    for t in T:
        E=np.array(t[2:]); 
        def ang(V): return np.arctan2(V[:,0],V[:,2]),np.arcsin(V[:,1]/np.linalg.norm(V,axis=1)),np.linalg.norm(V,axis=1)
        a,b,c=[ang(X[k]-E) for k in 'ABC']
        # heading away/toward factor
        fa=np.cos(Y['A']-a[0]); fb=np.cos(Y['B']-b[0])
        for i in np.where(a[2]<900)[0]:
            for j in np.where(b[2]<900)[0]:
                dy=(a[0][i]-b[0][j]+math.pi)%(2*math.pi)-math.pi; m=b[0][j]+dy/2; pm=(a[1][i]+b[1][j])/2; cp=math.cos(pm)
                if abs(dy)*cp>math.radians(26) or abs(a[1][i]-b[1][j])>math.radians(19): continue
                cy=((c[0]-m+math.pi)%(2*math.pi)-math.pi)*cp; cz=c[1]-pm
                g=(abs(cy)<math.radians(25))&(abs(cz)<math.radians(20))
                if not g.any(): continue
                n=min(1,(420/a[2][i])**2)+min(1,(420/b[2][j])**2)
                R.append((n,t[0],round(t[1],3),Q[i],Q[j],a[2][i],b[2][j],math.degrees(dy),math.degrees(a[1][i]-b[1][j]),fa[i],fb[j],g.sum(),c[2][g].min()))
    R.sort(reverse=True); print(len(R)); 
    for r in R[:40]: print(*[round(float(x),2) for x in r])
