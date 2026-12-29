import math,sys,json,time,pickle,shutil; from emu import *; from c2 import *; from bot import T2; from vol import Idx,S as SEED
# args: tag, load, idx, throws:[[frame,pool_z_key]], end ; pools keyed 0,1,2 in spawner list order
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); X=Idx(); X.i,X.v=a['idx']; last=[X.v]
shutil.copy('/tmp/w/'+a['load'],e.R+'state/'); B=T2(e); log=[]; ev=[]; seen=set(); th=a['throws']; t0=time.time()
def cb(e):
    if e.f==2: e.load(a['load'])
    if e.f<6: return
    s=e.w(SEED); n=0
    if s!=last[0]: n=X.to(s); last[0]=s
    ps=pokes(e); log.append((e.f,n,X.i,[(p['obj'],p['id'],p['P'],p['Y'],p['t']) for p in ps if p['id'] in(58,59)]))
    for p in ps:
        if p['id'] in(58,59) and p['obj'] not in seen: seen.add(p['obj']); ev.append((e.f,'SPAWN',{58:'growlithe',59:'ARCANINE'}[p['id']],[round(x) for x in p['P']],'idx',X.i))
    sp=[p['P'] for p in ps if p['id']==1026]
    S=snap(e); b=0
    nx=next((t for t in th if t[0]+4>e.f),None)
    if nx and len(sp)==3:
        tg=sp[nx[1]]; q=S['eye']; dd=math.hypot(tg[0]-q[0],tg[2]-q[2]); r=B.solve(S,[tg[0]+(tg[0]-q[0])/dd*a.get('far',0),tg[1]+a.get('dy',0),tg[2]+(tg[2]-q[2])/dd*a.get('far',0)])
        if r:
            b,ey,ep=B.track(S,*r)
            if nx[0]<=e.f<nx[0]+4: b|=64
            if e.f==nx[0]: ev.append((e.f,'throw',nx[1],'idx',X.i,'err',round(ey,3),round(ep,3),[round(x) for x in S['eye']]))
        elif e.f==nx[0]: ev.append((e.f,'out of range',nx[1]))
    e.btn.value=b
    if e.f%a.get('every',10**9)==0: e.shot(f'/tmp/w/sh/{tag}_{e.f:05d}.png')
    if e.f>=a['end']: e.stop()
e.run(cb); pickle.dump((ev,log),open(f'/tmp/w/{tag}.pp','wb')); print(*ev,sep='\n')
