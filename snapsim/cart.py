"""Cart, camera and throws of every course, one call per game step, same arithmetic as the game (cart.c, item.c).
  co=course('river'); q=co.start(); kind=co.step(q,buttons,stickx,sticky); if kind in(0xA3,0xA2): item=co.throw(q,kind)"""
import ctypes as C,numpy as np,os,gzip
HERE=os.path.dirname(os.path.abspath(__file__)); L=C.CDLL(HERE+'/libcart.so')
VIB=dict(river=(15,1.5),cave=(40,1.5),valley=(10,2.),rainbow=(35,1.5))     # camera bobbing: height, degrees per step
class An(C.Structure): _fields_=[(k,C.c_float) for k in 'inv time ini tar rate trate'.split()]+[('path',C.c_uint32),('kind',C.c_int)]
class Nd(C.Structure): _fields_=[('a',An*10),('left',C.c_float),('passed',C.c_float),('speed',C.c_float),('list',C.c_uint32),('rot',C.c_float*3),('pos',C.c_float*3),('scl',C.c_float*3),('lv',C.c_int)]
F=C.c_float;I=C.c_int;V=C.c_float*3
class St(C.Structure): _fields_=[('blk',I),('m',F),('cp',F),('mul',F),('spd',F),('pos',V),('rot',V),('n',Nd*4),('pitch',F),('rx',I),('ry',I),('tgt',V),('ax',F),('ay',F),('tsm',F),('dash',F),('sx',F),('sy',F),('yaw',F),('tds',F),('dir',F),('cd4',F),('cosv',F),('sinv',F),('pp',V),('vel',V),('eye',V),('at',V),('vib',F),('vibph',F),('di',I),('turn',I),('zoom',I),('zi',I),('thr',I),('prev',I),('stop',I),('vibon',I),('ze',V),('za',V),('zde',V),('zda',V),('zse',F),('zsa',F),('fovy',F),('aspect',F),('thrown',I),('minp',F),('maxp',F),('vamp',F),('vspd',F),('atime',F),('tdy',F),('tdz',I),('pht',I),('mpt',I),('vv',F*2),('ce',V),('ca',V),('te',V),('t',I)]
assert C.sizeof(St)==L.sizes()
class Course:
    def __init__(s,ram): s.ram=(C.c_uint8*len(ram)).from_buffer_copy(ram); s.c=C.create_string_buffer(L.sizecourse()); s.nb=L.course(s.c,s.ram)
    def start(s): q=St(); L.init(s.c,C.byref(q)); return q
    def step(s,q,cur,x,y): return L.step(s.c,C.byref(q),int(cur),int(x),int(y))
class It(C.Structure): _fields_=[('pos',V),('vel',V),('prev',V),('rest',F),('kind',I),('state',I),('hit',I)]
assert C.sizeof(It)==L.sizeit()
def cpy(q): z=type(q)(); C.memmove(C.byref(z),C.byref(q),C.sizeof(q)); return z
def _throw(s,q,kind): t=It(); L.itnew(C.byref(q),kind,C.byref(t)); return t
def _itstep(s,blk,t,sph=()): a=(F*(4*max(1,len(sph))))(*[x for p in sph for x in p]); return L.itstep(s.c,int(blk),C.byref(t),len(sph),a)
def _flight(s,blk,t,sph=(),n=400):
    a=(F*(4*max(1,len(sph))))(*[x for p in sph for x in p]); o=np.zeros((n,4),np.float32); k=L.flight(s.c,int(blk),C.byref(t),len(sph),a,n,o.ctypes.data_as(C.c_void_p)); return o[:k]
Course.throw=_throw; Course.itstep=_itstep; Course.flight=_flight
def _landings(s,q,kind=0xA3,contact=1):
    """landing table for every crosshair spot: array [rx+60, ry+90] of (x,y,z,steps,ok)"""
    from concurrent.futures import ThreadPoolExecutor
    o=np.zeros((121,111,5),np.float32); f=lambda a:L.landings(s.c,C.byref(q),kind,contact,a,min(a+8,61),o.ctypes.data_as(C.c_void_p))
    with ThreadPoolExecutor(4) as ex: list(ex.map(f,range(-60,61,8)))
    return o
def _road(s,block,lines=5,every=4,speed=0):
    """camera places (eye) along one block, for several lines across the road; bobbing not included"""
    E=[]
    for cp in np.linspace(0,1,lines):
        q=s.start(); k=0
        while q.blk<=block and k<60000:
            q.cp=float(cp); q.rx=0; b=q.blk; m=q.m; s.step(q,0x10 if q.blk<block else speed,0,0); k+=1
            if q.blk==block and k%every==0: E.append((*q.eye[:],q.m,float(cp)))
            if q.m==m and q.blk==b: break
    return np.array(E)
Course.landings=_landings; Course.road=_road
def course(name):
    """course from courses/<name>.ram.gz (beach tunnel volcano river cave valley); Course(bytes) takes any 4 MB dump"""
    c=Course(gzip.open(f'{HERE}/courses/{name}.ram.gz').read()); c.vib=VIB.get(name); return c
def _start(s,wait=0):
    """state just before the first moving step. wait: steps the course was already running (intro), it sets the bobbing"""
    q=St(); L.init(s.c,C.byref(q)); v=getattr(s,'vib',None)
    if v: q.vamp,q.vspd=v; L.bob(C.byref(q),wait+1)
    return q
Course.start=_start
Course.shift=lambda s,old_blk,item: L.itshift(s.c,int(old_blk),C.byref(item))
