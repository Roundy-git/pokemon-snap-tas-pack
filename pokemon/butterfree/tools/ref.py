import sys; A=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
seed=int(A[1]); sec=float(A[2]); files=A[3].split(','); out=A[4]; LM=float(A[5])
from fast import *
random.seed(seed); t0=time.time()
def fix(g):
    for k in 'ABC': q,l,a,t=g[k]; g[k]=(q,max(0,min(l,{'A':800,'B':400,'C':2600}[k])),0,t)
    g['lat']=max(-LM,min(LM,g['lat'])); return g
def mt(g,w):
    h=mut(g,w)
    if random.random()<.35: k=random.choice('ACCB'); q,l,a,t=h[k]; h[k]=(q,l+random.gauss(0,(250 if k=='C' else 60)*w),a,t)
    if random.random()<.25: h['lat']=g['lat']+random.gauss(0,15*w)
    if random.random()<.15: k=random.choice('ABC'); q,l,a,t=h[k]; h[k]=(q,l,a,random.uniform(0,100))
    return fix(h)
def soft(x):
    v=lambda i:(200+800*(min(x['clr'][i],768)-4)/764)*min(1,x['clr'][i]/max(1,x['tot'][i])) if x['clr'][i]>=4 else 0
    return (2*max(v(0),v(1))+min(v(0),v(1))+v(2)+2000)*(x['score']>3000)
pop=[]
for f in files: pop+=[(s,g,None) for s,g in pickle.load(open(f,'rb'))]
r=oracle.prun([photo(g) for _,g,_ in pop],n=2); pop=[(soft(x),g,x) for x,(_,g,_) in zip(r,pop)]
while time.time()-t0<sec:
    pop.sort(key=lambda p:-p[0]); pop=pop[:60]; w=max(.06,.35*(1-(time.time()-t0)/sec)); C=[]
    for _ in range(3000):
        p=pop[min(int(random.expovariate(.12)),len(pop)-1)]; h=mt(p[1],w*random.choice((.3,1,1))); C.append((fast(h)[1],id(h),h))
    C.sort(key=lambda c:-c[0]); hs=[c[2] for c in C[:260]]; r=oracle.prun([photo(h) for h in hs],n=2); pop+=[(soft(x),h,x) for x,h in zip(r,hs)]
pop.sort(key=lambda p:-p[2]['score']); pickle.dump([(p[2]['score'],p[1]) for p in pop[:60]],open(out,'wb')); s,g,x=pop[0]; E=eye(g['s'],g['lat'])
print(x['score'],x['clr'][:3],x['tot'][:3],'d',[round(np.linalg.norm(PT[q].at(g[q][0])[0]+[0,g[q][1],0]-E)) for q in 'ABC'],'s',round(g['s']),'lat',round(g['lat']),'lifts',[round(g[q][1]) for q in 'ABC'],'q',[round(g[q][0],3) for q in 'ABC'],'t',[round(g[q][3],1) for q in 'ABC'],'pit',round(math.degrees(g['pit'])),flush=True)
