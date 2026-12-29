from sq import *
import lib; from lib import *; from search import best_aim,at_of,angles
import re,glob,random
VL.panq.restype=fl; VL.proxq.restype=fl
AV={}
def rescan():
    for f in glob.glob('/mnt/project-files/snapsim/cache/pose_7_*.pkl'):
        m_=re.match(r'.*pose_7_(\d+)_([\d.]+)\.pkl',f); t=float(m_.group(2)); a=int(m_.group(1))
        if t not in AV.setdefault(a,[]): AV[a].append(t)
rescan()
CELL=pickle.load(open('/srv/q/cells.p','rb')); _T={}
def ter(e):
    k=min(range(len(CELL)),key=lambda i:math.dist(CELL[i][1][::2],e[::2]))
    if k not in _T: _T[k]=_ter('valley',1,CELL[k][1])
    return _T[k]
_ter=lib.terrain; lib.terrain=lambda l,b,e:ter(e)
PS={6:74,7:75,8:76,9:80,11:77,12:78,13:79}
def near(a,t): return min(AV[a],key=lambda u:abs(u-t)) if a in AV else None
def eye(z): return (z.c.pos[0],z.c.pos[1]+100,z.c.pos[2]) if 0 else tuple(z.c.eye[:])
def scene(z,exact=False):
    ms=[dict(id=7,anim=v.an if v.an in AV else 0,time=v.at if exact else near(v.an if v.an in AV else 0,v.at),pos=(v.x,v.y,v.z),yaw=v.yaw%6.283185,pose=PS.get(v.an,0)) for v in z.v if v.st>=EMG]
    s,m=compose('valley',1,ms,eye(z)); apples(s,z); prep(s); return s,m
APR=16.
_t=(1+5**.5)/2; _V=np.array([(-1,_t,0),(1,_t,0),(-1,-_t,0),(1,-_t,0),(0,-1,_t),(0,1,_t),(0,-1,-_t),(0,1,-_t),(_t,0,-1),(_t,0,1),(-_t,0,-1),(-_t,0,1)])/math.sqrt(1+_t*_t)
_F=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)])
def apples(s,z):
    # apples lying or flying can hide a part of a Squirtle
    P=[tuple(t.pos) for t in z.it if t.state>0 and t.kind==0xA3]
    if not P: return
    nm,nv,nt=len(s['mats']),len(s['verts']),len(s['tris']); inf=max(i for i,q in enumerate(s['info']) if q['tex']<0 and q['ton']==0 and q['gm']==s['info'][-1]['gm']); M=[];V=[];T=[]
    for k,p in enumerate(P):
        M.append((np.array([APR/100,0,0,0,0,APR/100,0,0,0,0,APR/100,0,*p,1.])*65536).astype(np.int32)); v=np.zeros((12,7),np.int32); v[:,0]=nm+k; v[:,1:4]=np.round(_V*108); V.append(v); t=np.zeros((20,4),np.int32); t[:,:3]=_F+nv+12*k; t[:,3]=inf; T.append(t)
    s['mats']=np.concatenate([s['mats']]+[np.array(M,np.int32)]); s['verts']=np.concatenate([s['verts']]+V).astype(np.int32); s['tris']=np.concatenate([s['tris']]+T).astype(np.int32); s['seg']=np.concatenate([s['seg'],np.array([[-1,nt,nt+20*len(P)]],np.int32)])
def shot(z,floor=0,exact=False):
    s,m=scene(z,exact); e=eye(z); b=best_aim(s,m,e,floor=floor); return b[0],b[1],b[2],(fast(s,e,at_of(e,b[1],b[2]),m) if b[0] else None)
def sd(r): return 'size %d pose %d same %s clr %s/%s i%d'%(r.size,r.posepts,r.same,list(r.clr)[:r_n(r)],list(r.tot)[:r_n(r)],r.idx) if r else ''
r_n=lambda r:4
def fin(w,R,T):
    z=cpw(w)
    for a in R:
        if not VL.doact(co.c,C.byref(z),C.byref(Act(*a))): return None
    T=int(T); T+=(z.c.t+T)&1  # only even steps are drawn, the photo shows a drawn step
    if not VL.tofq(co.c,C.byref(z),int(T)) or z.near<12 or any(v.st==FALL for v in z.v): return None
    return z
def dsc(z): e=eye(z); return ' '.join('%s:%s@%.0f d%d(%d,%d)'%(NMN[i],SN[v.st],v.at,math.hypot(v.x-e[0],v.z-e[2]),v.x,v.z) for i,v in enumerate(z.v) if v.st>=EMG)+' eye(%d,%d,%d) m%.3f'%(*e,z.c.blk+z.c.m)
def panq(w,R,T,secs,seed,T0,stall=22):
    a=(Act*16)(*[Act(*x) for x in R]); n=it(len(R)); t=it(T); ev=it(); v=VL.panq(co.c,C.byref(w),a,C.byref(n),C.byref(t),C.c_double(secs),C.c_ulonglong(seed),fl(T0),stall,C.byref(ev)); return v,[AT(x) for x in a[:n.value]],t.value,ev.value
def ldb(b): w=W3(); C.memmove(C.byref(w),b,len(b)); return w
