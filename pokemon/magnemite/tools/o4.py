# real room: cart on the track, ground heights from the game
from mg import *; import time
z=np.load('/tmp/mg/g5.npz'); GH,GT,gx,gz=z['H'],z['T'],z['xs'],z['zs']; bad=set([0x7f6633])
def gnd(x,zz):
    i=(zz-gz[0])/20; j=(x-gx[0])/20; a,b=int(i),int(j)
    if a<0 or b<0 or a>=len(gz)-1 or b>=len(gx)-1: return None
    if GT[int(round(i)),int(round(j))]==0x7f6633: return None
    f,g=i-a,j-b; return float((GH[a,b]*(1-g)+GH[a,b+1]*g)*(1-f)+(GH[a+1,b]*(1-g)+GH[a+1,b+1]*g)*f)
tr={}
for f in('g2.p','g1.p'):
    for x in pickle.load(open('/tmp/w/bz/'+f,'rb')):
        s=x[0]
        if s['k']==5 and s['p']<.5834: tr[s['p']]=s['eye']
TP=np.array(sorted(tr)); TE=np.array([tr[p] for p in TP])
def eyeat(p): return [float(np.interp(p,TP,TE[:,k])) for k in range(3)]
def bld(cfg,q,DM=250.):
    p=.12+q[0]*.46; E=eyeat(p); cx,cy,cz=E[0],E[1]-100,E[2]; az=(q[1]*2-1)*math.pi; D=DM+q[2]*80
    h=D
    for _ in range(3):
        x,zz=cx+h*math.sin(az),cz+h*math.cos(az); y=gnd(x,zz)
        if y is None: return None
        h=math.sqrt(max(D*D-(y-cy)**2,1))
    my=(q[3]*2-1)*math.pi; tm=.7*int(q[4]*2.99); yaw=az+(q[5]-.5); pit=(q[6]-.5)*1.2; M=[('hit',tm,x,y,zz,my)]
    n=1 if cfg!='II' else 2
    if cfg in('I','IF'): M.append(('hit',tm,x,y+115,zz,my))
    for j in range(n):
        a=(q[7+3*j]*2-1)*math.pi; r=12+q[8+3*j]*250; X,Z=x+r*math.sin(a),zz+r*math.cos(a); Y=gnd(X,Z)
        if Y is None: return None
        M.append(('pulse',q[9+3*j]*28,X,Y,Z,a+math.pi))
    if cfg=='IF': M[0],M[1]=M[1],M[0]
    return tuple(E),yaw,pit,M
def ev(cfg,q):
    a=bld(cfg,q)
    return -1 if a is None else score(*a,want=0)[1]
def opt(cfg,seed,secs,nd=13):
    rng=np.random.default_rng(seed); t0=time.time(); B=[]
    while time.time()-t0<secs:
        Q=rng.random((300,nd)); s=[ev(cfg,q) for q in Q]; i=int(np.argmax(s)); q,v=Q[i],s[i]; b=(v,q)
        for i in range(4000):
            c=np.clip(q+rng.normal(size=nd)*(.25*.9985**i+.002)*(rng.random(nd)<.3),0,1); w=ev(cfg,c)
            if w>=v or rng.random()<math.exp((w-v)/(40*.998**i+.01)):
                q,v=c,w
                if v>b[0]: b=(v,c.copy())
        B.append(b)
    return sorted(B,key=lambda r:-r[0])
if __name__=='__main__':
    terrain(False); cfg,seed,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); B=opt(cfg,seed,secs); pickle.dump(B,open('o4_%s_%d.p'%(cfg,seed),'wb')); print(cfg,len(B))
    for v,q in B[:5]:
        a=bld(cfg,q); terrain(True); s=score(*a); terrain(False); print(int(v),'with walls',s[0],'p %.3f'%(.12+q[0]*.46),'eye',[round(k) for k in a[0]],'yaw %.2f pit %.2f'%a[1:3],[(m[0],round(m[1],1),[round(k) for k in m[2:5]],round(m[5],1)) for m in a[3]],s[2][:,3].tolist())
