from g import *
VL=C.CDLL('/srv/dt/libds.so'); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg endf reached ended loops lt path turn'.split()]+[(k,fl) for k in 'ex cx cz bd px pz pd'.split()]+[(k,it) for k in 'cmd csrc ty seq f200 f800 tk'.split()]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*3),('it',It*8),('id',it*8),('step',it),('nthrow',it),('nrand',it),('nseq',it),('ev',it*8)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
SN='IDLE WALK APP EAT FLEE HIT FALL LIE GETUP NEWD'.split(); IDLE,WALK,APP,EAT,FLEE,HIT,FALL,LIE,GETUP,NEWD=range(10)
ram=open('/srv/dt/ram.bin','rb').read(); w32=lambda a:struct.unpack('>I',ram[a&0x7fffff:(a&0x7fffff)+4])[0]
AK={w32(0x802C6538+20*i+8):i for i in range(8)}; AK.update({w32(0x802C6870+20*i+8):10+i for i in range(9)})
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
def wb(b): z=W3(); C.memmove(C.byref(z),b,C.sizeof(z)); return z
def mons3(g):
    """the three Pokemon that count: Bulbasaurs in block 1 still whole, then Dittos, in list order"""
    return [m for m in g.mons() if m["z"]>3000 and not(m['id']==1 and AK.get(m['an'])==7)]
def world(g):
    z=g.z; w=W3(); w.c=z; ids={}; of=OFFW[z.blk]
    for k in range(3): w.v[k].st=-1
    for k,i in enumerate(g.items()[:8]):
        t=w.it[k]; t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; t.prev[:]=t.pos[:]; t.rest=i['rest']; t.kind=i['id']; t.state=i['st']; w.id[k]=k+1; ids[i['o']]=k+1
    w.nthrow=len(ids)
    for k,m in enumerate(mons3(g)[:3]):
        v=w.v[k]; v.x,v.y,v.z=m['x']-of[0],m['y'],m['z']-of[1]; v.y=m['y']; v.yaw=m['yaw']; v.at=m['at']; v.an=AK[m['an']]; v.ty=int(m['id']==132); v.seq=k+1; v.f200=v.f800=1; v.ap=ids.get(m['ap'],0); v.tg=ids.get(m['it'],-1); v.lt=1; a=v.an
        v.st={0:IDLE,1:IDLE,2:IDLE,3:WALK,4:APP,5:HIT,6:EAT,10:IDLE,11:WALK,12:APP,13:HIT,14:FALL,15:LIE,16:GETUP,17:EAT,18:NEWD}[a]
        if v.st==NEWD: v.f800=0
        if v.st==WALK:
            v.path=6; v.lt=5; v.loops=m['lc']; v.bd=v.yaw-math.pi/2; v.cx=v.x-500*math.sin(v.bd); v.cz=v.z-500*math.cos(v.bd); v.px,v.pz=v.x,v.z
        if v.st in(APP,EAT): v.path={APP:1,EAT:2}[v.st]; v.turn=2 if v.st==APP else 0
    w.nseq=3
    return w
def dsc(w): of=OFFW[w.c.blk]; return [(round(v.x+of[0]-500),round(v.z+of[1]-4000),round(v.yaw,2),v.an,round(v.at,1),SN[v.st],v.tg) for v in sorted(w.v,key=lambda v:v.seq)]
def gsc(g): return [(round(m['x']-500),round(m['z']-4000),round(m['yaw'],2),AK.get(m['an']),round(m['at'],1),hex(m['tg'])) for m in mons3(g)]
_q=St(); VL.init(co.c,C.byref(_q)); VL.loadct()
