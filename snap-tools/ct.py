# args: tag dashframes n_flicks(right+back). reports M2 idle time when cart reaches photo spot
from c2 import *
tag,D,F=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); st={}; R=0x1000
def cb(e):
    e.btn.value=0
    if e.f==5: e.load('prespawn.st')
    if e.f<8: return
    c=e.w(0x80382C30); x=e.rf(c+0x3c); m=[p for p in pokes(e) if p['id']==52 and p['P']]; m2=[p for p in m if abs(p['P'][1]-323)<2]
    if 'n' not in st:
        if D: e.btn.value=R
        if m2: st['n']=e.f
        return
    n=e.f-st['n']
    if n<D: e.btn.value=R
    k=n-D-60
    for i in range(F):
        if 0<=k-i*36<3: e.btn.value=0x100
        if 18<=k-i*36<21: e.btn.value=0x200
    if m2 and m2[0]['P'][0]<0 and x<-2000 and x>=-2117: print(f'dash {D} flicks {F}: frames {n} idle {m2[0]["t"]%50:.1f} x {x:.0f}'); e.stop()
    if n>900: print('timeout',x); e.stop()
e.run(cb)
