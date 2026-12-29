import numpy as np; from b import *; from cart import *
import itertools,ctypes
BT={'A':0x8000,'B':0x4000,'Z':0x2000,'R':0x10,'C_Up':8,'C_Down':4,'C_Left':2,'C_Right':1,'Start':0}
bits=lambda b:sum(BT[w] for w in b.split())
AN={}
ANN=['idle','walk','run','hit','fall','lie','getup','eat']
co=course('river'); co.start()
class G:
    """game with the simulator beside it. s.z simulator state, s.inp inputs since s.root"""
    def __init__(s,tag,secs=110,normal=False):
        if normal: os.environ['BZAPP']='/srv/bz/app'
        s.e=Biz('v'+tag,secs=secs); s.e.step(); s.inp=[]; s.z=None; s.up=(0,0,0); s.err=0; s.lag=[]
    def load(s,n):
        s.e.load(st(n)); s.e.c={}
        s.inp,s.z,s.up=pickle_load(n)
        s.err=0; s.lag=[]
    def save(s,n): s.e.save(st(n)); pickle.dump((s.inp,None if s.z is None else bytes(s.z),s.up),open('/srv/rv/st/%s.p'%n,'wb'))
    def cart(s): return cart(s.e)
    def step(s,b='',x=0,y=0):
        x,y=int(round(x)),int(round(y)); s.e.step(b,x,y); s.inp.append((b,x,y)); u=(bits(b),x,y); c=cart(s.e); n=0
        if s.z is None:
            if c['blk']==0 and c['m']>0:
                Q=[co.start(w) for w in range(240)]; s.z=Q[0]; s.H=Q; s.Hz=s.z
            else: s.up=u; return 0
        # several possible simulator states are kept while the game is seen in the middle of a step
        H=s.H if getattr(s,'H',None) and s.Hz is s.z else [s.z]; pool=list(dict.fromkeys([u,s.up,getattr(s,'up2',s.up)])); A=[]; seen=set(); t0=s.z.t
        def er_(z): return abs(z.blk+z.m-c['blk']-c['m'])*1000+abs(z.cp-c['lat'])*100+sum(abs(z.eye[i]-c['eye'][i]) for i in range(3))*.05+sum(abs((z.at[i]-z.eye[i])-(c['at'][i]-c['eye'][i])) for i in range(3))*.2
        for m in range(0,4):
            for h in H:
                for sq in ([()] if m==0 else [q for q in itertools.product(pool,repeat=min(m,2))] if m<3 else [(q,)*m for q in pool]):
                    z=cpy(h)
                    for a in sq: co.step(z,*a)
                    k=bytes(z)
                    if k in seen: continue
                    seen.add(k); A.append((er_(z),m,z))
            if min(A,key=lambda q:q[0])[0]<.02: break
        best=min(A,key=lambda q:(round(q[0],4),q[1])); g_=[q[2] for q in sorted(A,key=lambda q:q[0]) if q[0]<max(.02,best[0]+.35 if best[0]>=.02 else 0)][:14] if not getattr(s,'boot',1) else [q[2] for q in sorted(A,key=lambda q:q[0]) if q[0]<.05][:40]; s.boot=0 if len(A)<200 else 1
        s.err=max(s.err,best[0]); s.last=best[0]; s.z=best[2]; s.H=g_; s.Hz=s.z; n=s.z.t-t0; s.up2=s.up; s.up=u
        if n!=1: s.lag.append((len(s.inp),n))
        return n
    def mons(s,ids=(1,)):
        e=s.e; b=e.w(0x80366BAC); out=[]
        if not b>>31: return out
        d=e.w(b+4); O=[100*e.rf(d+4+4*i) for i in range(3)]; o=e.w(0x8004A9F4); k=0
        while o>>31 and k<80:
            k+=1; u=e.w(o+0x58)
            if u>>31 and e.w(u) in ids:
                t=e.w(e.w(o+0x48)+0x4c); r=e.rd(u,0x110); tr=e.rd(t+8,28); f=lambda q:struct.unpack('>f',r[q:q+4])[0]; w=lambda q:struct.unpack('>I',r[q:q+4])[0]
                x,y,z=struct.unpack('>3f',tr[:12]); yaw=struct.unpack('>f',tr[0x18:0x1c])[0]
                out.append(dict(o=o,id=w(0),loc=(x,y,z),x=x+O[0],y=y,z=z+O[2],yaw=yaw,at=e.rf(o+0x4c),an=AN.get(w(0x80),w(0x80)),tg=w(0xac)&0xffff,pf=w(0x8c),pd=f(0x6c),ap=w(0x64),it=w(0x70),path=w(0x94)!=0,cnt=w(0x90),base=w(0x74),cx=struct.unpack('>3f',r[0x100:0x10c]),lc=w(0x14),fl=struct.unpack('>H',r[8:10])[0]))
            o=e.w(o+4)
        return out
    def items(s):
        e=s.e; b=e.w(0x80366BAC); d=e.w(b+4); O=[100*e.rf(d+4+4*i) for i in range(3)]; out=[]; o=e.w(0x8004A9F8); n=0
        while o>>31 and n<14:
            n+=1; u=e.w(o+0x58)
            if u>>31:
                m=e.w(o+0x48); a=e.w(u); out.append(dict(o=o,id=a>>24,st=(a>>16)&255,rest=e.rf(u+4),v=[e.rf(u+8+4*i) for i in range(3)],p=[e.rf(m+0x1c+4*i)+O[i] for i in range(3)]))
            o=e.w(o+4)
        return out
    def T(s): return s.e.w(0x80040CF4)
def pickle_load(n):
    i,z,u=pickle.load(open('/srv/rv/st/%s.p'%n,'rb'))
    if z is not None: q=St(); ctypes.memmove(ctypes.byref(q),z,ctypes.sizeof(q)); z=q
    return list(i),z,u
W=lambda z:(z.eye[0]+OFFW[z.blk][0],z.eye[1],z.eye[2]+OFFW[z.blk][1])
