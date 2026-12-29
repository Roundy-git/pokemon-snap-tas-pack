from cl import *
import ctypes as ct
_S=ct.CDLL('/tmp/r/libsim.so'); _b=ct.create_string_buffer(open('/tmp/r/ram4.bin','rb').read(),0x800000); _S.init(_b,ct.c_uint32(0x802fba88)); dp=ct.POINTER(ct.c_double)
_S.ground.restype=ct.c_double; _S.ground.argtypes=[ct.c_double,ct.c_double,dp,ct.POINTER(ct.c_int)]
def ground(x,z): t=ct.c_int(); N=(ct.c_double*3)(); h=_S.ground(x,z,N,ct.byref(t)); return h,t.value&0xffffff,list(N)
A=lambda v:(ct.c_double*len(v))(*[float(x) for x in v])
def fly(p,v,ball=0,S=()):
    o=A([0]*3); h=ct.c_int(); f=A([0]*4); s=[x for q in S for x in q]; r=_S.fly(A(p),A(v),o,ball,A(s) if s else None,len(S),ct.byref(h),f); return r,list(o),h.value,list(f)
TD=1870.
def vel(eye,yaw,pit,cv=(0,0,0)):
    d=[TD*math.cos(pit)*math.sin(yaw),TD*math.sin(pit)+100,TD*math.cos(pit)*math.cos(yaw)]; n=math.sqrt(sum(x*x for x in d)); return [50*d[i]/n+cv[i] for i in range(3)]
def solve(eye,tx,tz,cv=(0,0,0),S=(),ball=0,lo=-.7,hi=.65,want='flat'):
    """aims landing at rest near tx,tz: returns sorted list (miss,yaw,pit,steps)"""
    R=[]; y0=math.atan2(tx-eye[0],tz-eye[2])
    for p in np.arange(lo,hi,.01):
        r,o,h,f=fly(eye,vel(eye,y0,p,cv),ball,S)
        if h>=0 or r<=0: continue
        R.append((math.hypot(o[0]-tx,o[2]-tz),y0,p,r))
    R.sort(); out=[]
    for m,y,p,r in R[:4]:
        b=(m,y,p,r); st=.01
        while st>.0003:
            im=False
            for dy,dp_ in((st,0),(-st,0),(0,st),(0,-st)):
                r,o,h,f=fly(eye,vel(eye,b[1]+dy,b[2]+dp_,cv),ball,S)
                if h>=0 or r<=0: continue
                d=math.hypot(o[0]-tx,o[2]-tz)
                if d<b[0]-1e-6: b=(d,b[1]+dy,b[2]+dp_,r); im=True
            if not im: st/=2
        out.append(b)
    return sorted(out)
def aim(e):
    O=off(e); t=[e.rf(0x80382C1C+4*i)+O[i] for i in range(3)]; E=cart(e)['eye']; d=[t[i]-E[i] for i in range(3)]; return E,math.atan2(d[0],d[2]),math.asin(d[1]/math.sqrt(sum(x*x for x in d)))
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
class Pl:
    def __init__(s,tag,state,secs=300): s.e=Biz(tag,secs=secs); s.e.step(); s.e.load(state); s.inp=[]; s.hist=[]; s.on=None
    def step(s,b='',x=0,y=0): s.e.step(b,x,y); s.inp.append((b,x,y)); s.on and s.on(s)
    def turn(s,yaw,pit,tol=.004,mx=200,cap=64):
        px=py=0; n=0
        while n<mx:
            E,y,p=aim(s.e); dy,dp_=wr(yaw-y),pit-p
            if abs(dy)<tol and abs(dp_)<tol: break
            x=max(-cap,min(cap,-dy*400)); v=max(-cap,min(cap,dp_*400))
            x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
            if abs(dy)>=tol and abs(x)<7: x=math.copysign(7,-dy)
            if abs(dp_)>=tol and abs(v)<7: v=math.copysign(7,dp_)
            s.step('',int(round(x)),int(round(v))); n+=1
        return n
