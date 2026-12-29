from b import *; from cart import *
import itertools,ctypes
BT={'A':0x8000,'B':0x4000,'Z':0x2000,'R':0x10,'C_Up':8,'C_Down':4,'C_Left':2,'C_Right':1,'Start':0}
bits=lambda b:sum(BT[w] for w in b.split())
AN={0x80164440:0,0x801638e0:1,0x80163e80:2,0x801672a0:3,0x80167e40:4,0x80164bb0:5,0x80166600:6,0x801690e0:7,0x80168870:8,0x80165100:9}
ANN=['idle','walk','run','hit','fall','lie','getup','eat','emerge','dig','?']
SW=27
co=course('valley'); co.start()
WP=[(0,0,0),(0,0,4000),(4000,0,4000),(2000,-2000,12000),(8000,-5000,12000),(14000,-6000,12000),(16000,-7000,20000)]; OFFW=[(p[0],p[2]) for p in WP]; OFFY=[p[1] for p in WP]
class G:
    """game with the simulator beside it. s.z simulator state, s.inp inputs since s.root"""
    def __init__(s,tag,secs=110,normal=False):
        if normal: os.environ['BZAPP']='/srv/bz/app'
        s.e=Biz('v'+tag,secs=secs); s.e.step(); s.inp=[]; s.z=None; s.up=(0,0,0); s.err=0; s.lag=[]
    def load(s,n):
        s.e.load(st(n)); s.e.c={}
        s.inp,s.z,s.up=pickle_load(n)
        s.err=0; s.lag=[]
    def save(s,n): s.e.save(st(n)); pickle.dump((s.inp,None if s.z is None else bytes(s.z),s.up),open('/srv/v/st/%s.p'%n,'wb'))
    def cart(s):
        # the camera shakes after a Geodude lands: the picture uses the shake value of the step before
        c=cart(s.e); v=s.e.rf(0x80382C48); s.shk=v; h=getattr(s,'shh',[0.]); 
        if v!=h[-1]: h=(h+[v])[-4:]
        else: h=h[-4:]
        s.shh=h; c['shs']=list(dict.fromkeys(h[::-1])) if any(h) else [0.]
        if len(h)>1 and v==0 and h[-1]==0: s.shz=getattr(s,'shz',0)+1; s.shh=[0.] if s.shz>3 else h
        else: s.shz=0
        return c
    def step(s,b='',x=0,y=0):
        x,y=int(round(x)),int(round(y)); s.e.step(b,x,y); s.inp.append((b,x,y)); u=(bits(b),x,y); c=s.cart(); n=0
        if s.z is None:
            if c['blk']==0 and c['m']>0: s.z=co.start(SW)
            else: s.up=u; return 0
        # several possible simulator states are kept while the game is seen in the middle of a step
        H=s.H if getattr(s,'H',None) and s.Hz is s.z else [s.z]; pool=list(dict.fromkeys([u,s.up,getattr(s,'up2',s.up)])); A=[]; seen=set(); t0=s.z.t
        def er_(z): return abs(z.blk+z.m-c['blk']-c['m'])*1000+abs(z.cp-c['lat'])*100+(abs(z.eye[0]-c['eye'][0])+abs(z.eye[2]-c['eye'][2])+min(abs(z.eye[1]-c['eye'][1]+q_) for q_ in c['shs']))*.05+sum(abs((z.at[i]-z.eye[i])-(c['at'][i]-c['eye'][i])) for i in range(3))*.2+min(.012,.002*abs(z.rx-rx_)+.02*abs(z.ax-ax_))
        rx_=struct.unpack('>i',s.e.rd(0x80382C14,4))[0]; ax_=s.e.rf(0x80382C28)
        for m in range(0,4):
            for h in H:
                for sq in ([()] if m==0 else [q for q in itertools.product(pool,repeat=min(m,2))] if m<3 else [(q,)*m for q in pool]):
                    z=cpy(h)
                    for a in sq: co.step(z,*a)
                    k=bytes(z)
                    if k in seen: continue
                    seen.add(k); A.append((er_(z),m,z))
            if min(A,key=lambda q:q[0])[0]<.02: break
        best=min(A,key=lambda q:(round(q[0],4),q[1])); g_=[q[2] for q in sorted(A,key=lambda q:q[0]) if q[0]<max(.02,best[0]+6 if best[0]>=.02 else 0)][:24]
        s.err=max(s.err,best[0]); s.last=best[0]; s.z=best[2]; s.H=g_; s.Hz=s.z; n=s.z.t-t0; s.up2=s.up; s.up=u
        if n!=1: s.lag.append((len(s.inp),n))
        return n
    def mons(s,ids=(27,)):
        e=s.e; b=e.w(0x80366BAC); out=[]
        if not b>>31: return out
        d=e.w(b+4); O=[100*e.rf(d+4+4*i) for i in range(3)]; o=e.w(0x8004A9F4); k=0
        while o>>31 and k<40:
            k+=1; u=e.w(o+0x58)
            if u>>31 and e.w(u) in ids:
                t=e.w(e.w(o+0x48)+0x4c); r=e.rd(u,0x110); tr=e.rd(t+8,28); f=lambda q:struct.unpack('>f',r[q:q+4])[0]; w=lambda q:struct.unpack('>I',r[q:q+4])[0]
                x,y,z=struct.unpack('>3f',tr[:12]); yaw=struct.unpack('>f',tr[0x18:0x1c])[0]
                out.append(dict(o=o,id=w(0),loc=(x,y,z),x=x+O[0],y=y,z=z+O[2],yaw=yaw,at=e.rf(o+0x4c),an=AN.get(w(0x80),-1),tg=w(0xac)&0xffff,pf=w(0x8c),pd=f(0x6c),ap=w(0x64),it=w(0x70),path=w(0x94)!=0,cnt=w(0x90),base=w(0x74),cx=struct.unpack('>3f',r[0x100:0x10c]),lc=w(0x14),fl=struct.unpack('>H',r[8:10])[0],hid=e.w(o+0x50),tan=w(0x10),ma=w(0x80),rad=f(0x58),hs=f(0x98)))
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
    i,z,u=pickle.load(open('/srv/v/st/%s.p'%n,'rb'))
    if z is not None: q=St(); ctypes.memmove(ctypes.byref(q),z,ctypes.sizeof(q)); z=q
    return list(i),z,u
W=lambda z:(z.eye[0]+OFFW[z.blk][0],z.eye[1],z.eye[2]+OFFW[z.blk][1])
