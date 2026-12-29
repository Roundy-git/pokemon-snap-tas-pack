import math,sys,json,time,pickle; from emu import *; from c2 import *; from bot import T2; from vol import Idx,S as SEED
# power-on replay. args: tag, delay (menu frames), apple (rel frame), throws [[rel frame,pool]]
a=json.loads(sys.argv[1]); tag=a['tag']; e=Emu('/tmp/w/snap.z64',tag); X=Idx(); last=[1]; B=T2(e); D=a.get('delay',0); R=[None]; ev=[]; seen=set(); log=[]
d=np.frombuffer(open('/tmp/w/roundy_save.fla','rb').read(),'>u4').astype('<u4').tobytes()
for n in ['Pokemon Snap (U) [!].fla','POKEMON SNAP.fla']: open(e.R+'save/'+n,'wb').write(d)
DN=2952790016
menu=[(600,16),(700,16),(800,16),(900,128),(1000,128),(1200+D,128),(1330+D,128),(1420+D,DN),(1440+D,DN),(1470+D,128),(1550+D,128)]
def cb(e):
    b=0; s=e.w(SEED); n=0
    if s!=last[0]:
        n=X.to(s); last[0]=s
        if R[0] is None: R[0]=e.f; ev.append((e.f,'first roll'))
    if R[0] is None:
        for f,k in menu:
            if f<=e.f<f+4: b|=k
        if e.f>3500: print('stuck'); e.stop()
    else:
        r=e.f-R[0]
        if n: log.append((r,n,X.i))
        if a['apple']<=r<a['apple']+4: b|=128
        if r>=2548:
            ps=pokes(e)
            for p in ps:
                if p['id'] in(58,59) and p['obj'] not in seen: seen.add(p['obj']); ev.append((r,'SPAWN',{58:'growlithe',59:'ARCANINE'}[p['id']],'idx',X.i))
            sp=[p['P'] for p in ps if p['id']==1026]; S=snap(e); nx=next((t for t in a['throws'] if t[0]+4>r),None)
            tg=q=None
            if len(sp)==3:
                q=S['eye']
                if nx:
                    tg=sp[nx[1]]; dd=math.hypot(tg[0]-q[0],tg[2]-q[2]); T=[tg[0]+(tg[0]-q[0])/dd*40,tg[1]+100,tg[2]+(tg[2]-q[2])/dd*40]
                    z=B.solve(S,T)
                    if z:
                        b,ey,ep=B.track(S,*z)
                        if nx[0]<=r<nx[0]+4: b|=64
                elif r>2940:
                    A=[p['P'] for p in ps if p['id']==59]
                    if A:
                        c=[sum(v)/len(A) for v in zip(*A)]; yaw=math.atan2(c[0]-q[0],c[2]-q[2]); b,ey,ep=B.aim(S,yaw,-.12)
        if r in a.get('shots',[]): e.shot(f'/tmp/w/sh/{tag}_{r:05d}.png')
        if r>=a.get('end',2990): ev.append((r,'end idx',X.i)); e.stop()
    e.btn.value=b
e.run(cb); pickle.dump((ev,log),open(f'/tmp/w/{tag}.fp','wb')); print(*ev,sep='\n')
