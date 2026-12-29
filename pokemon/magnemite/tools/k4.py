from sg2 import *
from ph import prun
import time
# worker of n: base, list tb, aims, tz, dA, photo aim
PH=0x800B0598; w,W3=int(sys.argv[1]),int(sys.argv[2]); base=sys.argv[3]; G=eval(sys.argv[4]); tmax=float(sys.argv[5]) if len(sys.argv)>5 else 95
t00=int(base.split('_')[-1]); T0=time.time(); c=Run('k4%d'%w,base); e=c.e; L0=list(c.log); n0=len(L0); xy=(c.x,c.y)
def slots(): return e.rd(PH,0x3a0*12)
def one(tb,y,p,tz,dA,yf,pf,save=None):
    e.load(S+base+'.State'); c.log=list(L0); c.x,c.y=xy; n=t00
    while n<tb-1: c.trk(y,p,mx=60,dead=.012); n+=1
    cr=cross(e); c.step('B',c.x,c.y); n+=1; ph0=slots(); an=[]
    while n<tz+dA+4:
        b=('Z' if n+1>=tz else '')+(' A' if n+1==tz+dA else ''); cy,cp,_=cross(e); fx=max(-60,min(60,-wrap(yf-cy)*620)); fy=max(-76,min(76,(pf-cp)*400)); c.step(b.strip(),fx,fy,slew=12); n+=1; r=raw(e); an.append((n,row(e,r[1])[2]))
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
if __name__=='__main__' and len(sys.argv)>4 and G:
    for g in G[w::W3]:
        if time.time()-T0>tmax: print('time'); break
        d=one(*g[:7],save='k4_'+'_'.join(str(v) for v in g[:7]))
        q=d.get('score'); q=q[0] if isinstance(q,list) else q; print(g[:7],'cr',d.get('cr'),'hit',d['hit'],'v',d.get('vy'),d.get('vp'),[(a,)+tuple(v5) for a,_,v5 in d.get('ent',[])],isinstance(q,dict) and (q['score'],q['same'],q['px'][:3],q['tot'][:3],q['ctr'][:3],q['pic'][:3]) or q,flush=True)
    e.close()
