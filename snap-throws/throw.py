# Finds real inputs that throw an apple exactly on a cart snap and land it at a chosen point.
# python3 throw.py tag srcState spot Tx Tz Tmin out slideX slideZ
#   srcState  name in SNAP_W, with srcState.sl (pickled list of (buttons,x,y)) next to this script
#   spot      m:line:level from spots_table.py      Tx Tz  wanted rest point, course units
#   Tmin      earliest game tick (0x80040CF4) for the last approach: it stalls with C-left/C-right until then
#   slideX/Z  guess of how far the apple slides after its first hit (corrected from real misses anyway)
# env: COURSE BLK MLO MHI; SEC seconds; TOL units; GN correction gain; SIDE=R stall the other way; DW=(0,3) longer turns;
#      END=C_Left finish facing left; SD=[x,z] keep the rest point within 597 of a Pokemon standing there
# writes out.best; then python3 mk.py srcState out newState
import os,time; t0=time.time()
from snapthr import *
tag,src,sp,tx,tz,Tmin,out,dx,dz=sys.argv[1:10]; Tmin=int(Tmin); WANT=(float(tx),float(tz)); T=[WANT[0]-float(dx),WANT[1]-float(dz)]
m,j,lv=sp.split(':'); r=[x for x in SP[int(j)] if abs(x['m']-float(m))<2e-4 and x['lv']==int(lv)][0]; rng=random.Random(tag); WT=int(os.environ.get('WT','15')); WL=eval(os.environ.get('WL','None')); IT=int(os.environ.get('IT','200000')); W0=int(os.environ.get('W0','6'))
log=pickle.load(open(src+'.sl','rb')); t=Th('a3'+tag,src,log,88); e=t.e; best=None; it=0
def shoot(xs,p):
    n0=[o for o,_ in items(e)]; y=0.
    for i,x in enumerate(xs[:-1]):
        s=st(e); ep=p-cur(e,s['E'])[1]; wy=max(-75,min(75,ep*170)); wy=0 if abs(ep)<.006 else math.copysign(max(7,abs(wy)),wy); 
        if len(xs)-i<5: wy=0
        y+=max(-16,min(16,wy-y)); e.step('',x,int(y) if abs(y)>=6 and wy else 0)
    return t.shoot([xs[-1]],200)
sols=0
GN=float(os.environ.get('GN','.8'))
SV=W_+'/_a3%s.State'%tag; done=0; END=t0+float(os.environ.get('SEC','72'))
while time.time()<END and not done:
    t.load(src,log); k=0; L=[]
    x0=rng.choice(eval(os.environ.get('X0','(0,30,-30,70,-70,50,-50)')))
    while st(e)['p']<r['m']-.1*SCL: e.step()      # ride up to the spot
    for _ in range(rng.randint(0,W0)): e.step('',x0,0)
    while st(e)['T']<Tmin or k%2:
        b=(('C_Right','C_Left') if os.environ.get('SIDE') else ('C_Left','C_Right'))[k%2]; w=rng.choice(WL) if WL else (WT if rng.random()<.8 else rng.randint(WT,WT+4))
        for q in range(2): e.step(b)
        xx=rng.choice(eval(os.environ.get('XX','(0,30,-30,70,-70,50,-50)')))
        w+=rng.choice(eval(os.environ.get('DW','(0,)'))) if k%2==0 else 0
        for q in range(w): e.step('',xx if q>13 and k%2==0 else 0,0)
        k+=1
    if os.environ.get('END'):
        for q in range(2): e.step(os.environ['END'])
        for q in range(rng.randint(15,18)): e.step('',0,0)
    e.save(SV); lg=list(e.log); fail=0; first=1; cpl=None
    while time.time()<END:
        it+=1
        if not first: e.load(SV); e.c={}; e.log=list(lg)
        first=0
        s=st(e); q=getS(e); 
        if s['p']>r['m']-.008*SCL: print('passed',s['T'],s['p']); break
        cpe=cpl if cpl is not None else max(.02,s['lat']-(.0049*(r['m']-s['p'])/(.00051*SCL) if os.environ.get('END') else 0)); E,Q,PV=snap(r,cpe); sol=aim(E,PV,T)
        if not sol: print('noaim','m',round(s['p'],4),'cp',round(s['lat'],2),'cpe',round(cpe,2),'T',s['T']); break
        p,yw,_=min(sol,key=lambda a:abs(a[0])); yn=yw-(hd(r['m'])-hd(s['p'])); cy,cpit=cur(e,s['E']); gt=G3(q)-wrap(yn-cy)
        R=search3(q,r['j'],r['lv'],r['m'],gt,seed=it,iters=IT)
        if not R: 
            fail+=1
            if fail>2: print(it,'no script T',s['T'],'m',round(s['p'],4),'cp',round(s['lat'],2),'cpe',round(cpe,2),'gt',round(gt,2),'left',round((r['m']-s['p'])/STEP)); break
            continue
        xs=min(R,key=lambda a:abs(a[0]-gt))[2]; cpl=run(q,xs)[-1][1]; o=shoot(xs,p); d=(o['rest'][0]-WANT[0],o['rest'][2]-WANT[1]); ok=abs(math.hypot(o['pv'][0],o['pv'][2]))>8
        print(it,'T',s['T'],'+',len(xs),'nsol',len(R),'speed',round(math.dist(o['v'],(0,0,0)),1),'snap',ok,'cp',round(cpe,2),round(cpl,2),'hit',o['hit'],'rest',[round(v) for v in o['rest']],'aim',[round(v,3) for v in o['aim']],'want',round(float(p),3),round(float(yw),3),flush=True)
        SD=eval(os.environ.get('SD','None'))
        if SD and math.dist(SD,(o['rest'][0],o['rest'][2]))>597: d=(d[0]*3,d[1]*3)
        if not ok: continue
        if best is None or math.hypot(*d)<best[0]: best=(math.hypot(*d),list(e.log)[:t.after],o); pickle.dump(best,open(out+'.best','wb'))
        if math.hypot(*d)<float(os.environ.get("TOL","28")): done=1; break
        T[0]-=max(-150,min(150,d[0]*GN)); T[1]-=max(-150,min(150,d[1]*GN))
print('its',it,'BEST',best and round(best[0])); e.close()
