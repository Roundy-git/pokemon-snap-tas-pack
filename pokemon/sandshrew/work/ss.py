from g import *
VL=C.CDLL('/srv/v/libss.so'); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg endf reached ended loops path turn'.split()]+[(k,fl) for k in 'ex pd vx vy vz ty'.split()]+[(k,it) for k in 'cmd csrc aux'.split()]+[(k,fl) for k in 'cx cy cz'.split()]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*6),('it',It*8),('id',it*8),('step',it),('nthrow',it),('nrand',it),('ev',it*8),('shn',it),('shv',fl)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
SN='HID EMG IDLE WALK RUNC APP EAT EATC FALL LIE GETUP HIT GWALL GFALL GLAND GIDLE GHOME'.split()
for i_,n_ in enumerate(SN): globals()[n_]=i_
NMN=['G1','G2','G3','S1','S3','S2']
VL.reach.restype=fl
_q=St(); VL.init(co.c,C.byref(_q))
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
GP=[(895.7063598632812,296.86798095703125,1823.00146484375,1.3209542036056519),(1845.0914306640625,305.6178283691406,1374.2001953125,0.7484878301620483),(3001.837646484375,257.9348449707031,719.79296875,0.6246001124382019)]
SP=[(684.4530029296875,82.35823822021484,1529.919921875,4.0876),(2661.280029296875,100.00032043457031,601.72314453125,4.5993),(1934.219970703125,100.00035858154297,865.89208984375,4.4923)]
def world(z,gp=None):
    w=W3(); C.memmove(C.byref(w.c),C.byref(z),C.sizeof(z))
    for k in range(6):
        v=w.v[k]; p=(gp or GP)[k] if k<3 else SP[k-3]; v.x,v.y,v.z,v.yaw=p; v.st=GWALL if k<3 else HID; v.an=10 if k<3 else 9; v.at=0; v.cx,v.cy,v.cz=v.x,v.y+(84.5 if k<3 else -130),v.z
    return w
def reach(z,p,rad,kind=0xA2):
    b=(C.c_int*3)(); d=VL.reach(co.c,C.byref(z),kind,(fl*3)(*p),fl(rad),b); return d,tuple(b)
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
def yb(v,x=0): C.c_float.in_dll(VL,'YB').value=v; C.c_float.in_dll(VL,'XB').value=x
def cm(a,b): C.c_float.in_dll(VL,'CM0').value=a; C.c_float.in_dll(VL,'CM1').value=b
def snapb(w,mon,m0,jmin,cset=3,secs=10,seed=1,kind=0xA2,tx=0,tz=0,tol=40):
    o=(C.c_int*1200)(); i=(C.c_double*8)(); k=VL.snapb(co.c,C.byref(w),kind,mon,fl(m0),fl(jmin),cset,C.c_double(secs),C.c_ulonglong(seed),o,400,fl(tx),fl(tz),fl(tol),i); return [tuple(o[3*j:3*j+3]) for j in range(k)],list(i)
def seq(w,L):
    for u in L: wstep(w,*u)
