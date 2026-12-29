"""Rough-then-fine search. Rough: few aims, cheap upper bound; anything that cannot beat the best so far is dropped at once. Fine: only around the best few."""
import numpy as np,os,time
from concurrent.futures import ThreadPoolExecutor
from ph import fast,shoot,prep
UP,DOWN=np.radians(75),np.radians(-35)     # tilt searched. With the stick alone the game stops at 45 up and 22.5 down; more needs a crosshair already pointing there before zooming
def at_of(eye,yaw,pitch): return np.asarray(eye,np.float32)+np.float32(20)*np.array([np.cos(pitch)*np.sin(yaw),np.sin(pitch),np.cos(pitch)*np.cos(yaw)],np.float32)
def angles(eye,at): d=np.asarray(at,float)-np.asarray(eye,float); return float(np.arctan2(d[0],d[2])),float(np.arcsin(d[1]/np.linalg.norm(d)))
def centres(s):
    """middle of each Pokemon in the scene"""
    m=np.asarray(s['mats']).reshape(-1,4,4)/65536.; v=s['verts']; o=[]
    for g,a,b in s['seg']:
        if g<0 or a==b: continue
        w=v[np.unique(s['tris'][a:b,:3])]; h=np.c_[w[:,1:4],np.ones(len(w))]; q=np.einsum('ij,ijk->ik',h,m[w[:,0].astype(int)])[:,:3]; o.append((q.min(0)+q.max(0))/2)
    return o
def copy(s):
    """own copy for one thread: only the placed matrices are separate"""
    c=dict(s); prep(s) if '_c' not in s else None; c=dict(s); c['mats']=s['mats'].copy(); c['_a']=[c['mats'],*s['_a'][1:]]; return c
def best_aim(s,m,eye,floor=0,seeds=None,grid=3.,ring=2,top=3,steps=(1.5,.7,.35,.17,.08),stat=None):
    """best photo from this eye: (total, yaw, pitch). floor: a score to beat; returns (0,..) quickly when it can't"""
    r=np.radians; seen={}; best=[floor]
    def f(y,p):
        k=(round(y,5),round(p,5))
        if k in seen: return seen[k]
        if not DOWN<=p<=UP: seen[k]=0; return 0
        q=fast(s,eye,at_of(eye,y,p),m,cut=max(0,lim[0])); seen[k]=0 if q.idx==-2 else q.total; return seen[k]
    lim=[0]; S=[angles(eye,c) for c in centres(s)] if seeds is None else [tuple(x) for x in seeds]; R=[]
    for y,p in S:
        for i in range(-ring,ring+1):
            for j in range(-ring,ring+1):
                q=f(y+r(grid)*i/max(.3,np.cos(p)),p+r(grid)*j)
                if q: R.append((q,y+r(grid)*i/max(.3,np.cos(p)),p+r(grid)*j)); R.sort(reverse=True); R=R[:12]; lim[0]=max(R[min(len(R),6)-1][0]-600,0) if len(R)>=6 else 0
    if not R or R[0][0]<floor*.8: 
        if stat is not None: stat.append(len(seen))
        return R[0] if R else (0,0.,0.)
    T=[]; g=np.random.default_rng(1)
    for q in R:
        if all(abs(q[1]-t[1])+abs(q[2]-t[2])>r(2) for t in T): T.append(q)
    out=[]
    for q,y,p in T[:top]:
        for d in steps:
            d=r(d)
            while True:
                c=[(y+a*d,p+b*d) for a,b in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1))]; lim[0]=q; z=max((f(*x),*x) for x in c)
                if z[0]<=q: break
                q,y,p=z
        for rad in (.8,.4,.2):          # a few random tries around it, so it does not stay on a small bump
            for a,b in g.normal(0,r(rad),(12,2)):
                z=f(y+a,p+b)
                if z>q: q,y,p=z,y+a,p+b; lim[0]=q
        out.append((q,y,p))
    if stat is not None: stat.append(len(seen))
    return max(out)
def rough_fine(jobs,rough,fine,keep=12,threads=None,same=None):
    """jobs: any list. rough(job)->score, fine(job,score to beat)->tuple starting with the score. Best first"""
    n=threads or os.cpu_count()
    with ThreadPoolExecutor(n) as ex:
        q=list(ex.map(rough,jobs)); o=[]
        for i in np.argsort(q)[::-1]:
            if len(o)>=keep: break
            if same is None or not any(same(jobs[i],jobs[j]) for j in o): o.append(i)
        best=[0]
        def g(i): z=fine(jobs[i],best[0]); best[0]=max(best[0],z[0]); return (*z,int(i))
        return sorted(ex.map(g,o),key=lambda z:-z[0])
def best_spot(s,m,eyes,keep=12,threads=None,apart=20):
    """best photo over many camera places, all with this scenery: [(total,yaw,pitch,index of eye),...]"""
    prep(s)
    return rough_fine(list(eyes),lambda e:_rough(s,m,e),lambda e,b:best_aim(s,m,e,floor=b),keep,threads,lambda a,b:sum((x-y)**2 for x,y in zip(a,b))<apart**2)
def _rough(s,m,e):
    b=0
    for y,p in [angles(e,c) for c in centres(s)]:
        for i,j in((0,0),(4,0),(-4,0),(0,4),(0,-4)):
            q=fast(s,e,at_of(e,y+np.radians(i),p+np.radians(j)),m,cut=b)
            if q.idx!=-2: b=max(b,q.total)
    return b
