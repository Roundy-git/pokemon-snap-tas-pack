from g import *
VL=C.CDLL('/srv/rv/'+os.environ.get('RVL','librv.so')); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg endf reached ended loops lt path turn'.split()]+[(k,fl) for k in 'ex cx cz bd px pz pd'.split()]+[(k,it) for k in 'cmd csrc seq sub tk'.split()]+[('bvx',fl),('bvz',fl)]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*3),('it',It*8),('id',it*8),('step',it),('nthrow',it),('nrand',it),('nseq',it),('ev',it*8)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
SN='IDLE WALK APP EAT FLEE HIT PEST'.split(); IDLE,WALK,APP,EAT,FLEE,HIT,PEST=range(7)
AK={0x80121410:0,0x80123320:1,0x80124c20:2,0x8011f9d0:3,0x80120850:4,0x80125f00:5,0x80126680:6,0x80121a50:7,0x80125130:8,0x801283c0:9}
CTA=np.zeros((10,322,3),np.float32); CTA[:,:]=(0,44,2.5)
if os.path.exists('/srv/rv/ct.npy'): CTA=np.load('/srv/rv/ct.npy')
def setct(L=VL): L.setct(CTA.ctypes.data_as(C.c_void_p))
setct()
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
def wb(b): z=W3(); C.memmove(C.byref(z),b,C.sizeof(z)); return z
def mons3(g): return [m for m in g.mons() if m['loc'][1]>-60 or 1][:3]
def world(g,seen=None):
    z=g.z; w=W3(); w.c=z; ids={}; of=OFFW[z.blk]
    for k in range(3): w.v[k].st=-1
    for k,i in enumerate(g.items()[:8]):
        t=w.it[k]; t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; t.prev[:]=t.pos[:]; t.rest=i['rest']; t.kind=i['id']; t.state=i['st']; w.id[k]=k+1; ids[i['o']]=k+1
    w.nthrow=len(ids)
    for k,m in enumerate(mons3(g)):
        v=w.v[k]; v.x,v.y,v.z=m['x']-of[0],m['y'],m['z']-of[1]; v.yaw=m['yaw']; v.at=m['at']; v.an=AK.get(m['an'],0); v.seq=k+1; v.ap=ids.get(m['ap'],0); v.tg=ids.get(m['it'],-1); v.lt=1; a=v.an
        v.st={0:IDLE,1:IDLE,2:IDLE,3:WALK,4:APP,5:PEST,6:HIT,7:HIT,8:HIT,9:EAT}[a]
        if v.st==WALK: v.path=6; v.lt=5; v.bd=v.yaw-math.pi/2; v.cx=v.x-500*math.sin(v.bd); v.cz=v.z-500*math.cos(v.bd); v.px,v.pz=v.x,v.z
        if v.st==HIT: v.sub=a-6; v.lt=3 if a==7 else 1
        if v.st in(APP,EAT): v.path={APP:1,EAT:2}[v.st]; v.turn=2 if v.st==APP else 0
    w.nseq=3
    return w
def dsc(w): of=OFFW[w.c.blk]; return [(round(v.x+of[0],1),round(v.z+of[1],1),round(v.yaw,2),v.an,round(v.at,1),SN[v.st],v.tg) for v in w.v]
def gsc(g): return [(round(m['x'],1),round(m['z'],1),round(m['yaw'],2),AK.get(m['an']),round(m['at'],1),hex(m['tg']),hex(m['pf'])) for m in mons3(g)]
_q=St(); VL.init(co.c,C.byref(_q))
