from sg2 import *
from ph import prun
import time,random
# worker of n: base, list tb, aims, tz, dA, photo aim
PH=0x800B0598; w,W3=int(sys.argv[1]),int(sys.argv[2]); base=sys.argv[3]; G=eval(sys.argv[4]); tmax=float(sys.argv[5]) if len(sys.argv)>5 else 95
t00=int(base.split('_')[-1]); T0=time.time(); c=Run('k4%d'%w,base); e=c.e; L0=list(c.log); n0=len(L0); xy=(c.x,c.y)
def slots(): return e.rd(PH,0x3a0*12)
def one(tb,y,p,k,yf,pf,tz,dA,mx,save=None):
    def go(b=''):
        cy,cp,_=cross(e); c.step(b,max(-mx,min(mx,-wrap(yf-cy)*620)),max(-mx,min(mx,(pf-cp)*620)),slew=12)
    e.load(S+base+'.State'); c.log=list(L0); c.x,c.y=xy; n=t00
    while n<tb-1:
        if n<tb-1-k: c.trk(y,p,mx=60,dead=.012)
        else: go()
        n+=1
    cr=cross(e); go('B'); n+=1; ph0=slots(); an=[]
    while n<tz+dA+4:
        b=('Z' if n+1>=tz else '')+(' A' if n+1==tz+dA else ''); go(b.strip()); n+=1; r=raw(e); an.append((n,row(e,r[1])[2]))
        if n>=tz+dA:
            q=slots()
            if q!=ph0:
                j=next(j for j in range(12) if q[j*0x3a0:(j+1)*0x3a0]!=ph0[j*0x3a0:(j+1)*0x3a0]); rec=q[j*0x3a0:(j+1)*0x3a0]
                f=struct.unpack('>6f',rec[8:32]); d=[f[i+3]-f[i] for i in range(3)]
                en=[(int.from_bytes(rec[0x20+24*u:0x24+24*u],'big'),struct.unpack('>5f',rec[0x24+24*u:0x38+24*u])) for u in range(12)]; en=[((a>>13)&63,a&63,[round(v,1) for v in v5]) for a,v5 in en if a>>19==81]
                try: sco=prun([rec])
                except Exception as x: sco=x
                if save: c.keep(save); open(W+save+'.ph','wb').write(rec)
                return dict(tb=tb,cr=[round(v,3) for v in cr[:2]],tz=tz,dA=dA,hit=next((a[0] for a in an if a[1]!='run'),None),seen=n,vy=round(math.atan2(d[0],d[2]),3),vp=round(math.atan2(d[1],math.hypot(d[0],d[2])),3),ent=en,score=sco)
    return dict(tb=tb,tz=tz,dA=dA,hit=next((a for a in an if a[1]!='run'),None),none=1)

rng=random.Random(w*7+int(sys.argv[6])); CEN=eval(sys.argv[7]); best=None; SP=(0,.02,.02,1,.02,.03,0,0,6)
while time.time()-T0<tmax:
    if best and rng.random()<.6: g=list(best[1]); f=.4
    else: g=list(rng.choice(CEN)); f=1
    for i,v in enumerate(SP):
        if v and i not in (3,8): g[i]=round(g[i]+rng.uniform(-v,v)*f,3)
    g[3]=max(0,min(6,g[3]+rng.choice((-1,0,0,1)))); g[8]=int(max(40,min(76,g[8]+rng.randint(-6,6))))
    nm='kf%d_%d'%(w,int(time.time()*10)); d=one(*g,save=nm); q=d.get('score'); q=q[0] if isinstance(q,list) else q; v=q['score'] if q else 0
    if best is None or v>best[0]: best=(v,g)
    print(v,g,nm,'cr',d.get('cr'),'hit',d['hit'],'v',d.get('vy'),d.get('vp'),q and (q['same'],q['px'][:5]),flush=True)
e.close()
