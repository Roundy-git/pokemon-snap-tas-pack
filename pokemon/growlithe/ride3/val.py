# val.py : simulator against every real photo of both rides (places, turn, animation time, score)
from feed import *; from aim import *

from score import prun
for tag,wn in (('k6','k6f'),('m6','m6g')):
    X=pickle.load(open('PH_%s.p'%tag,'rb')); X=X[:40]; Q=prun([p[0] for p in X],n=4); w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0; Z=[]; z=cpw(w)
    for t in range(140): Z.append(cpw(z)); wstep(z,0x2000 if t>5 else 0,0,0)
    D=[];PE=[];YE=[];E2=[]
    for p,q in zip(X,Q):
        rec=p[0]; e,at,*_=view_of(rec); e=tuple(map(float,e)); G_=mons_of(rec)
        def f(z): return sum(min([math.hypot(v.x-m['pos'][0],v.z-m['pos'][2])+abs(v.at-m['time']) for v in z.v if v.an==m['anim']]+[50]) for m in G_)
        z=min(Z,key=f); mm=[min((v for v in z.v),key=lambda v:math.hypot(v.x-m['pos'][0],v.z-m['pos'][2])) for m in G_]
        PE+=[math.hypot(v.x-m['pos'][0],v.z-m['pos'][2]) for v,m in zip(mm,G_)]; YE+=[abs((v.yaw-m['yaw']+math.pi)%(2*math.pi)-math.pi) for v,m in zip(mm,G_)]
        def sc(M):
            s,m=compose('volcano',5,M,e); return fast(s,e,at,m).total
        a=sc([dict(id=58,anim=m['anim'],time=float(rt(m['anim'],m['time'])),pose=m['pose'],pos=m['pos'],yaw=m['yaw']) for m in G_])
        b=sc([dict(id=58,anim=v.an,time=float(rt(v.an,v.at)),pose=m['pose'],pos=(v.x,v.y,v.z),yaw=v.yaw) for v,m in zip(mm,G_)])
        D.append((q['score'],a,b))
    print(tag,len(D),'photos; place error max',round(max(PE),2),'turn max',round(max(YE),3)); D.sort(reverse=True); print(' game, simulator on game places, simulator all by itself',D[:12]); d=[b-g for g,a,b in D]; print(' sim-game: mean',round(np.mean(d)),'min',min(d),'max',max(d),'typical',np.median(np.abs(d)))
