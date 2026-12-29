# many short trials from a saved state. args: d nproc_seed ntrial
import sys,shutil; from real import *
d=int(sys.argv[1]); sd=int(sys.argv[2]); T=float(sys.argv[3]); import random,time; random.seed(sd)
N={33:342,34:343}[d]; YP={33:(-3.0818,.2525),34:(-3.079,.261)}[d]
e=Emu('/tmp/w/snap.z64',f'mu{d}{sd}'); shutil.copy(f'/tmp/w/emu/run_rez{d}{N}/state/s{d}.st' if 0 else f'/tmp/w/s{d}.st',e.R+'state/'); b=Bot(e); out=[]; st={}; t0=time.time()
def new():
    st.update(ty=YP[0]+random.gauss(0,.0018),tp=YP[1]+random.gauss(0,.006),mn=random.choice([6,7,8,9,10,12]),z=318+random.choice([0,0,1,2]),sh=N-1,log=[],f=e.f)
def cb(e):
    if e.f==4: e.load(f's{d}.st'); new(); return
    if e.f<4: return
    k=316+e.f-st['f']-1
    if k<317: e.btn.value=0; return
    S=snap(e); cy,cp=b.view(S); v=0
    if k>=st['z']: v|=0x20
    ey=wrap(st['ty']-cy); ep=st['tp']-cp
    if k<st['z'] or abs(ey)>.15: v|=b.aim(S,st['ty'],st['tp'])[0]
    elif k<N-1:
        def ax(er):
            if abs(er)<.0017: return 0
            return int(math.copysign(max(st['mn'],min(60,abs(er)*400)),-er))
        v|=((ax(ey)&255)<<16)|((ax(ep)&255)<<24)
    if st['sh']<=k<st['sh']+2: v|=0x80
    e.btn.value=v; st['log'].append((k,v))
    if len(out)==0 and k%4==0: print(k,hex(v),S['eye'],cy,cp,[ (round(p['P'][0]),round(p['t'],1)) for p in S['p'] if p['id']==75][:4],file=sys.stderr)
    if k==N+14:
        out.append((e.rd(0x800B0598,0x3a0),dict(st)))
        if time.time()-t0>T: e.stop(); return
        e.load(f's{d}.st'); new(); e.btn.value=0
e.run(cb); pickle.dump(out,open(f'/tmp/w/mu_{d}_{sd}.p','wb')); print(len(out))
