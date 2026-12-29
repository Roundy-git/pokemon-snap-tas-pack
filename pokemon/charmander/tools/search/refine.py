from beam import *
import beam as Bm
def simplan(s0,A,tr,tend=None,step=5,pmin=4.70,pmax=4.88,keep=False):
    """A: list (T,yaw,pit). best photo score from 38 steps after the last throw"""
    s=s0.copy()
    for a in A:
        d=int(a[0])-int(s[0]['T'])
        if d>0: cr.run(s,d)
        E=eye_p(tr(a[0])); cv=(eye_p(tr(a[0]+4))-E)/4; cr.add(s,E,vel(E,a[1],a[2],cv))
    cr.run(s,40); C=[]
    for q in range(60):
        T=int(s[0]['T']); p=tr(T)
        if p>pmax: break
        if p>pmin and (s[0]['c']['st'][:s[0]['n']]==2).any(): M=mons(s[0]); C.append((panoc(eye_p(p),M),T,p,M))
        cr.run(s,step)
    best=(0,); C.sort(key=lambda c:-c[0])
    for c in C[:2]:
        if c[0]<C[0][0]-60: break
        v,o=pano(eye_p(c[2]),c[3])
        if v>best[0]: best=(v,c[1],c[2],o,c[3])
    return best
def chain(j):
    sb,T0,p0,rate,A,seed,secs,lo=j; rng=np.random.default_rng(seed); tr=track(T0,p0,rate); s0=np.frombuffer(sb,cr.SM).copy(); A=[list(a[:3]) for a in A]
    b=simplan(s0,A,tr); C=b[0]; Ac=A; best=(b[0],[tuple(a) for a in A],b[1:]); t0=time.time(); n=0
    while time.time()-t0<secs:
        n+=1; X=[list(a) for a in Ac]; k=len(X)-1-min(len(X)-1,int(rng.exponential(1.2))); sc=10**(-2.3*rng.random()); r=rng.random()
        if r<.7: X[k][1]+=.12*sc*rng.normal(); X[k][2]+=.12*sc*rng.normal()
        elif r<.9: X[k][0]=int(X[k][0]+rng.integers(-12,13))
        elif r<.95 and len(X)>1: X.pop(k)
        elif len(X)<12: X.append([X[-1][0]+47+int(rng.integers(0,20)),X[-1][1]+.1*rng.normal(),X[-1][2]+.1*rng.normal()])
        if X[0][0]<lo or any(X[i+1][0]-X[i][0]<47 for i in range(len(X)-1)) or any(not -.7<x[2]<.55 for x in X): continue
        v=simplan(s0,X,tr); Te=60*(1-(time.time()-t0)/secs)+2
        if v[0]>C or rng.random()<math.exp((v[0]-C)/Te):
            C=v[0]; Ac=X
            if C>best[0]: best=(C,[tuple(a) for a in X],v[1:])
    return best+(n,)
def refine(s,T0,p0,plans,secs=60,rate=1.,lo=0,seed=0):
    with mp.get_context('fork').Pool(4) as pool:
        r=pool.map(chain,[(s.tobytes(),T0,p0,rate,plans[i%len(plans)],seed*100+i,secs,lo) for i in range(4)],chunksize=1)
    return sorted(r,key=lambda b:-b[0])
def desc(b):
    v,A,(Tp,pp,o,M)=b[:3]; return '%.0f photo T%d p%.3f main %d clr %s tot %s | %s'%(v,Tp,pp,o[3],o[4:10].astype(int),o[10:16].astype(int),[(int(a[0]),round(a[1],3),round(a[2],3)) for a in A])
def distinct(r,n=4):
    L=[]
    for b in r:
        if all(b[1][-1][:2]!=l[1][-1][:2] and (len(b[1])<2 or len(l[1])<2 or b[1][-2][:2]!=l[1][-2][:2]) for l in L): L.append(b)
        if len(L)==n: break
    return L
if __name__=='__main__':
    b,T,p=pickle.load(open('s0.p','rb')); s=np.frombuffer(b,cr.SM).copy(); r=distinct(pickle.load(open('b2.p','rb')),8); print([round(x[0]) for x in r])
    R=refine(s,T,p,[x[1] for x in r],secs=70,lo=T+10); 
    for x in R: print(x[3],desc(x))
    pickle.dump(R,open('rf.p','wb'))
