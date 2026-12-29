from g import *
VL=C.CDLL('/srv/ga/libds.so'); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg endf reached ended loops lt path turn'.split()]+[(k,fl) for k in 'ex cx cz bd px pz pd'.split()]+[(k,it) for k in 'cmd csrc ty seq f200 f800 tk'.split()]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*3),('it',It*8),('id',it*8),('step',it),('nthrow',it),('nrand',it),('nseq',it),('ev',it*8),('flute',it)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
SN='IDLE WALK RUNC ROAR APP EAT SHAKE HIT REST FLEE JUMP DANCE'.split(); IDLE,WALK,RUNC,ROAR,APP,EAT,SHAKE,HIT,REST,FLEE,JUMP,DANCE=range(12)
AK={0x8019f220:0,0x80199120:2,0x8019e850:3,0x801a3460:4,0x801a7210:5,0x80199fc0:6,0x801a4e60:7}
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
def wb(b): z=W3(); C.memmove(C.byref(z),b,C.sizeof(z)); return z
def mons3(g): return [m for m in g.mons() if m['id']==59]
def world(g):
    z=g.z; w=W3(); w.c=z; ids={}; of=OFFW[z.blk]
    for k in range(3): w.v[k].st=-1
    for k,i in enumerate(g.items()[:8]):
        t=w.it[k]; t.pos[:]=(i['p'][0]-of[0],i['p'][1],i['p'][2]-of[1]); t.vel[:]=i['v']; t.prev[:]=t.pos[:]; t.rest=i['rest']; t.kind=i['id']; t.state=i['st']; w.id[k]=k+1; ids[i['o']]=k+1
    w.nthrow=len(ids)
    for k,m in enumerate(mons3(g)[:3]):
        v=w.v[k]; v.x,v.y,v.z=m['x']-of[0],m['y'],m['z']-of[1]; v.yaw=m['yaw']; v.at=m['at']; v.an=AK[m['an']]; v.seq=k+1; v.f200=int(m['fl']&0x200>0); v.f800=int(m['fl']&0x800>0); v.ap=ids.get(m['ap'],0); v.tg=ids.get(m['it'],-1); v.lt=1; a=v.an
        v.st={0:IDLE,1:ROAR,2:WALK,3:RUNC,4:HIT,5:EAT,6:SHAKE,7:JUMP}[a]
        if a==3 and v.ap and v.tg==v.ap: v.st=APP; v.path=1; v.turn=2; v.lt=9999
        if v.st in (WALK,RUNC): v.path=6; v.lt=5; v.bd=v.yaw-math.pi/2; v.cx=v.x-500*math.sin(v.bd); v.cz=v.z-500*math.cos(v.bd); v.px,v.pz=v.x,v.z
        if v.st==EAT: v.path=2
        if v.st==JUMP: v.path=5
    w.nseq=3
    return w
def dsc(w): of=OFFW[w.c.blk]; return [(round(v.x),round(v.z),round(v.yaw,2),v.an,round(v.at,1),SN[v.st],v.tg) for v in sorted(w.v,key=lambda v:v.seq)]
def gsc(g): return [(round(m['x']-OFFW[5][0]),round(m['z']-OFFW[5][1]),round(m['yaw'],2),AK.get(m['an']),round(m['at'],1),hex(m['tg'])) for m in mons3(g)]
_q=St(); VL.init(co.c,C.byref(_q)); VL.loadct()
