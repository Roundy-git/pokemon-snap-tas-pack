# cont4.py SRC(state tag_I) OUTGLOB NEW N : best climbed throws (c4_*) with replanned rest -> NEW0.._(I+1) states + pools
from photo import *
import glob; from pen import pen
src,pat,new,N=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); I=int(src.split('_')[1]); inp0=pickle.load(open(src+'.p','rb'))[0]
def fp(s,P_):
    v,T,b=evalx(s,P_)
    if v<=0: return 0
    B=0
    for k in range(4):
        M=mons(b[0]); E=eyeS(b); w,o=pano(E,M)
        if w>0 and o[2]>-.39: B=max(B,w-pen(E,M,b[0]['a'][:b[0]['na']]))
        cr.run(b,1)
    return B
def jb(a):
    sb,rest,seed,secs=a; s=np.frombuffer(sb,cr.SM).copy(); g=random.Random(seed); t0=time.time(); L=[(fp(s,rest),rest)]
    for hot in(20,50):
        r=ann(s,rest,int(s[0]['T'])+44,secs/3,hot,seed); p=[tuple(x) for x in r[1]]; L.append((fp(s,p),p))
    L.sort(key=lambda x:-x[0]); b=L[0]
    while time.time()-t0<secs:
        z=10**g.uniform(-1.5,0); n=[(x[0]+int(round(g.gauss(0,6*z))),x[1]+g.gauss(0,.05*z),x[2]+g.gauss(0,.05*z)) for x in b[1]]; v=fp(s,n)
        if v>b[0]: b=(v,n)
    return b
import random
C=[]
for f in glob.glob(pat): C+=pickle.load(open(f,'rb'))
C.sort(key=lambda c:-c[0]); L=[]
for c in C:
    if all(abs(c[0]-l[0])>1 for l in L) and c[5] and c[6]: L.append(c)
    if len(L)==12: break
with mp.get_context('fork').Pool(4) as pool: Q=pool.map(jb,[(c[2],list(c[5]),i,18) for i,c in enumerate(L)],chunksize=1)
V=sorted(zip([q[0] for q in Q],L,[q[1] for q in Q]),key=lambda v:-v[0]); print([(round(v[0]),round(v[1][0]),len(v[2])) for v in V])
from lp import L as LP
P=LP('c4x'+new,'/srv/bz/w/%s.State'%src,60)
for k,v in enumerate(V[:N]):
    P.e.load('/srv/bz/w/%s.State'%src)
    for x in v[1][3][len(inp0):]: P.e.step(*x)
    t='%s%d_%d'%(new,k,I+1); P.e.save('/srv/bz/w/%s.State'%t); pickle.dump((v[1][3],v[1][4],v[2],v[0],v[1][2]),open(t+'.p','wb')); pickle.dump([(v[0],v[2])],open(t+'.pool','wb')); print(t,round(v[0]),v[2],flush=True)
P.e.close()
