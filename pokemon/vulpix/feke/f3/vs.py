from g import *
VL=C.CDLL('/srv/v/libvs.so'); fl=C.c_float; it=C.c_int
class Vx(C.Structure): _fields_=[(k,fl) for k in 'x y z yaw at'.split()]+[(k,it) for k in 'an st ap tg cnt endf reached ended loops path turn'.split()]+[(k,fl) for k in 'tx ty tz ex ez pd cx cy cz'.split()]+[(k,it) for k in 'cmd csrc hitby rnd sent faced stopped f200'.split()]
class W3(C.Structure): _fields_=[('c',St),('v',Vx*3),('it',It*8),('id',it*8),('nit',it),('tdel',it*8),('step',it),('nthrow',it),('nrand',it),('ev',it*8)]
assert C.sizeof(W3)==VL.sizew() and C.sizeof(Vx)==VL.sizev()
IDLE,WALK,RUNC,APP,EAT,FLEE,FALL,LIE,GETUP,HIT,GHIT,REC,PRUN,PEAT,PFALL,PLIE,PGET,PHIT=range(18)
SN='IDLE WALK RUNC APP EAT FLEE FALL LIE GETUP HIT GHIT REC PRUN PEAT PFALL PLIE PGET PHIT'.split()
TG={0x2098:None,0x2118:APP,0x2178:EAT,0x2278:FLEE,0x21d8:GHIT,0x2238:REC}
def wstep(w,cur,x,y): return VL.wstep(co.c,C.byref(w),int(cur),int(x),int(y))
def cpw(w): z=W3(); C.memmove(C.byref(z),C.byref(w),C.sizeof(w)); return z
def order(ms):
    """V1 (spawn block 2), V2, V3 by their base and first position; ms from G.mons in list order"""
    return ms
def setv(v,m,blk,ids):
    v.x,v.y,v.z=m['loc']; v.yaw=m['yaw']; v.at=m['at']; v.an=max(0,m['an']); s=TG.get(m['tg'],'n')
    if s is None: s=[IDLE,WALK,RUNC][m['an']] if m['an']<3 else IDLE
    if s=='n': s={3:HIT,4:FALL,5:LIE,6:GETUP,7:EAT,0:IDLE,1:WALK,2:RUNC}[m['an']]
    if not m['fl']&0x200:   # already sent to the end spot
        s={2:PRUN,7:PEAT,4:PFALL,5:PLIE,6:PGET,3:PHIT}.get(m['an'],PRUN); v.sent=1
    v.st=s; v.f200=1 if m['fl']&0x200 else 0; v.ap=ids.get(m['ap'],0); v.tg=ids.get(m['it'],-1); v.path={APP:1,EAT:2,FLEE:3,PRUN:4}.get(s,0) if m['path'] else 0; v.turn=1 if s in(APP,FLEE) else 0; v.cnt=m['cnt']; v.pd=m['pd']; v.cmd=v.loops=v.endf=0; v.ended=0 if m['path'] or s not in(APP,FLEE,PRUN) else 1; v.reached=1 if m['pf']&4 and 0 else 0
def world(z,mons,items):
    w=W3(); w.c=z; ids={}
    for k in range(3): w.v[k].st=-1
    for k,i in enumerate(items[:8]):
        t=w.it[k]; o=OFFW[z.blk]; t.pos[:]=(i['p'][0]-o[0],i['p'][1],i['p'][2]-o[1]); t.vel[:]=i['v']; t.prev[:]=t.pos[:]; t.rest=i['rest']; t.kind=i['id']; t.state=i['st']; w.id[k]=k+1; ids[i['o']]=k+1
    w.nthrow=len(items)
    for k,m in enumerate(mons[:3]): setv(w.v[k],m,z.blk,ids)
    return w,ids
_q=St(); VL.init(co.c,C.byref(_q))
