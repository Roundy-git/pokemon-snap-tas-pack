# args: dashframes flicks x_turn gap(frames between C presses). adds the stick turn to Meowth and zoom
from bot import *
D,F,XT,GAP=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); SEED=int(sys.argv[5]) if len(sys.argv)>5 else 60
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64'); st={}; R=0x1000; b=T2(e)
def cb(e):
    v=0
    if e.f==5: e.load('prespawn.st')
    if e.f<8: e.btn.value=0; return
    S=snap(e); x=S['eye'][0]; m2=[p for p in S['p'] if p['id']==52 and p['P'] and abs(p['P'][1]-323)<2]
    if 'n' not in st:
        if m2: st['n']=e.f
        e.btn.value=0; return
    n=e.f-st['n']; k=n-D-SEED
    if n<D: v=R
    for i in range(F):
        if 0<=k-i*2*GAP<3: v=0x100
        if GAP<=k-i*2*GAP<GAP+3: v=0x200
    if m2 and m2[0]['P'][0]<0 and x<-2000:
        if x>XT and v==0:
            v,ey,ep=b.track(S,1.90 if x<-2150 else 1.83,-.15); v&=0xffffffff
            if x>-2140: v=0x20
        if x>=-2117: print(f'dash {D} flicks {F} turn at {XT:.0f} gap {GAP}: frames {n} idle {m2[0]["t"]%50:.1f} yaw {b.view(S)[0]:.2f}'); e.stop()
    e.btn.value=v
    if n>900: print('timeout'); e.stop()
e.run(cb)
