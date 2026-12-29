from g import *
import os; VL=C.CDLL(os.environ.get('LIBSQ','/srv/v/libsq.so')); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg endf reached ended loops lt path turn k'.split()]+[(k,fl) for k in 'ex pd vy fy'.split()]+[(k,it) for k in 'cmd csrc aux push'.split()]+[(k,fl) for k in 'cx cy cz'.split()]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*5),('it',It*8),('id',it*8),('step',it),('nthrow',it),('nrand',it),('ev',it*8),('near',fl),('flu',it),('ftm',it),('fst',it),('pc',it),('did',it),('dst',it),('dp',fl*3)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
SN='HID SWIM GONE FLY EMG IDLE RND WALKC APP EAT FALL LIE GETUP HIT AWAY FLU'.split()
for i_,n_ in enumerate(SN): globals()[n_]=i_
NMN=list('DBECA')
_q=St(); VL.init(co.c,C.byref(_q))
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
def world(z): w=W3(); VL.winit(C.byref(w),C.byref(z)); return w
class Act(C.Structure): _fields_=[(k,it) for k in 'cnxykrw']
AT=lambda a:tuple(getattr(a,k) for k in 'cnxykrw')
VL.thr.restype=fl
def doact(w,a): return VL.doact(co.c,C.byref(w),C.byref(Act(*a)))
def thr(w,kind,mon=0,tx=0,tz=0,wmin=0,wmax=0,cm=8,r=0,secs=1.5,seed=1):
    b=Act(); d=VL.thr(co.c,C.byref(w),kind,mon,fl(tx),fl(tz),wmin,wmax,cm,r,C.c_double(secs),C.c_ulonglong(seed),C.byref(b)); return d,AT(b)
def run(w,n,b=0,x=0,y=0):
    for _ in range(n): wstep(w,b,x,y)
def show(w): return 'm %.4f cp %.2f '%(w.c.m,w.c.cp)+' '.join('%s:%s(%d,%d)'%(NMN[i],SN[v.st],v.x,v.z) for i,v in enumerate(w.v))+' items '+str([(hex(w.it[k].kind),w.it[k].state,round(w.it[k].pos[0]),round(w.it[k].pos[2])) for k in range(8) if w.it[k].state>0])+' rnd %d'%w.nrand
def lst(w,acts,tail=0):
    """inputs of the actions, taken from the simulator"""
    z=cpw(w); A=(Act*max(1,len(acts)))(*[Act(*a) for a in acts]); o=(C.c_int*(3*200*max(1,len(acts))+3000))(); n=VL.recact(co.c,C.byref(z),A,len(acts),o); L=[tuple(o[3*i:3*i+3]) for i in range(n)]
    for _ in range(tail): L.append((0,0,0)); wstep(z,0,0,0)
    return L,z
BN={0x8000:'A',0x4000:'B',0x2000:'Z',0x10:'R',8:'C_Up',4:'C_Down',2:'C_Left',1:'C_Right'}
bn=lambda b:' '.join(v for k,v in BN.items() if b&k)
def seq(w,L):
    for u in L: wstep(w,*u)
