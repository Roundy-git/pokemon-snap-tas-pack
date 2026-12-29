# rigged-roll tests. force: 'A' (every roll Arcanine) / 'N' (nothing); logs spawner locks
import math,sys,json,shutil; from emu import *; from c2 import *; from bot import T2; from vol import S as SEED
M=2**32
def rig(lo,hi,n):
    s=12345
    while True:
        s=(s*0x343FD+0x269EC3)%M; v=s
        for _ in range(n):
            v=(v*0x343FD+0x269EC3)%M
            if not lo<=((v>>16)*10>>16)<hi: break
        else: return s
a=json.loads(sys.argv[1]); tag=a['tag']; sd={'A':rig(0,2,7),'N':rig(7,10,9)}[a['force']]
e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); B=T2(e); ev=[]; seen=set(); th=a['throws']; lk=[None]; eye=[]
def cb(e):
    if e.f==2: e.load(a['load'])
    if e.f<6: return
    if e.f%200==0: eye.append((e.f,[round(e.rf(e.w(0x80382C30)+0x3c+4*i)) for i in (0,2)]))
    e.ww(SEED,sd); ps=pokes(e); sp=[p for p in ps if p['id']==1026]
    for p in ps:
        if p['id'] in(58,59) and p['obj'] not in seen: seen.add(p['obj']); ev.append((e.f,'SPAWN',{58:'G',59:'A'}[p['id']]))
    st=tuple(p['ud'][43]>>24==0x80 for p in sp)
    if st!=lk[0]: ev.append((e.f,'open',''.join('O' if x else '-' for x in st))); lk[0]=st
    S=snap(e); b=0; nx=next((t for t in th if t[0]+4>e.f),None)
    if nx and len(sp)==3:
        tg=sp[nx[1]]['P']; q=S['eye']; dd=math.hypot(tg[0]-q[0],tg[2]-q[2]); r=B.solve(S,[tg[0]+(tg[0]-q[0])/dd*40,tg[1]+100,tg[2]+(tg[2]-q[2])/dd*40])
        if r:
            b,ey,ep=B.track(S,*r)
            if nx[0]<=e.f<nx[0]+4: b|=64
            if e.f==nx[0]: ev.append((e.f,'throw',nx[1],round(dd),round(ey,2)))
        elif e.f==nx[0]: ev.append((e.f,'far',nx[1],round(dd)))
    e.btn.value=b
    if e.f>=a['end']: e.stop()
e.run(cb); print('EV',*ev); print('EV eye',eye)
