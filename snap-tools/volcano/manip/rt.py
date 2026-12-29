# real throws after a hands-off egg. args json: tag,d,throws:[[v25-local frame,pool]],aim0 (frame aiming starts),off:[x,z],wob,end
import math,sys,json,pickle,shutil,random; from emu import *; from c2 import *; from bot import T2; from vol import Idx,S as SEED
a=json.loads(sys.argv[1]); tag=a['tag']; d=a['d']; rnd=random.Random(a.get('seed',0)); e=Emu('/tmp/w/snap.z64',tag); X=Idx()
L=dict(x for x in pickle.load(open(f'/tmp/w/n{d}.np','rb')) if x[0]!='eye'); SV=max(720,d+421); X.i=L[SV]; v=1
for _ in range(X.i): v=(v*0x343FD+0x269EC3)&0xffffffff
X.v=v; last=[v]; src=f'/tmp/w/emu/run_n{d}/state/q{d}.st'; shutil.copy(src,e.R+'state/'); B=T2(e); ev=[]; seen=set(); log=[]; off=a.get('off',[0,0])
def cb(e):
    if e.f==2: e.load(f'q{d}.st')
    if e.f<6: return
    f=e.f+SV-2; s=e.w(SEED)
    if s!=last[0]: X.to(s); last[0]=s
    ps=pokes(e); log.append((f,X.i)); b=0
    for p in ps:
        if p['id'] in(58,59) and p['obj'] not in seen: seen.add(p['obj']); ev.append((f,{58:'growlithe',59:'ARCANINE'}[p['id']],[round(x) for x in p['P']],'idx',X.i))
    sp=[p['P'] for p in ps if p['id']==1026]; nx=next((t for t in a['throws'] if t[0]+4>f),None)
    if nx and len(sp)==3 and f>=a.get('aim0',SV+40):
        S=snap(e); tg=sp[nx[1]]; q=S['eye']; dd=math.hypot(tg[0]-q[0],tg[2]-q[2])
        r=B.solve(S,[tg[0]+(tg[0]-q[0])/dd*40+off[0],tg[1]+100,tg[2]+(tg[2]-q[2])/dd*40+off[1]])
        if r:
            b,ey,ep=B.track(S,*r)
            if f<nx[0]-15 and rnd.random()<a.get('wob',0): b=0
            if nx[0]<=f<nx[0]+4: b|=64
            if f==nx[0]: ev.append((f,'throw',nx[1],'idx',X.i,round(ey,3),round(ep,3),round(dd)))
        elif f==nx[0]: ev.append((f,'out of range',nx[1]))
    e.btn.value=b
    if e.f>=a['end']-SV+2: e.stop()
e.run(cb); pickle.dump((a,ev,log),open(f'/tmp/w/rt/{tag}.p','wb')); print(*ev,sep='\n')
