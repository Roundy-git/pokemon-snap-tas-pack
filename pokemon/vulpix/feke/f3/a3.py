# record: lure V2,V3 to one apple, ball one, apples again
from aim import *
which=sys.argv[1]; g=G('a3'+which); g.load('B29'); t0=time.time(); LOG=[]
def lg(n=0): LOG.append(dict(n=len(g.inp),T=g.T(),mons=g.mons(),items=g.items(),z=bytes(g.z),seed=g.e.w(0x80040F40),eb=g.last))
def vp(o): return [m for m in g.mons() if m['o']==o][0]
O=[m['o'] for m in g.mons()]; print([hex(o) for o in O])
seqs={'a':[('A',(-600,2000)),('B','V2'),('A',(-650,2150)),('B','V1'),('A',(-800,1900)),('A','V2')],'b':[('A',(-650,1950)),('A',(-700,2050)),('B','V1'),('B','V2'),('A',(-600,2000)),('A',(-750,2100)),('B',(-650,2000))]}[which]
for k,(bt_,tg) in enumerate(seqs):
    if time.time()-t0>85: break
    while g.z.thr>22: lg(g.step('C_Left' if 0 else ''))
    p=vp(O[int(tg[1])]) if isinstance(tg,str) else None; tgt=(p['x'],p['z']) if p else tg
    A=aimfor(g.z,tgt,[23,27],hold=0,which='first' if bt_=='B' or p else 'rest',btn=0x4000 if bt_=='B' else 0x8000,its=90); a=A[0]; print(k,bt_,tg,'err',round(a[0]),a[1:4],'t',round(time.time()-t0),flush=True)
    for _ in range(a[1]): lg(g.step('',a[2],a[3]))
    lg(g.step(bt_,a[2],a[3])); lg(g.step(''))
for _ in range(150):
    if time.time()-t0>95: break
    lg(g.step(''))
pickle.dump(LOG,open('a3%s.log'%which,'wb')); print(time.time()-t0,g.err,W(g.z)); g.e.close()
