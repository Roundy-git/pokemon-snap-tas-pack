import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
from fast import *
seed,sec=int(A_[1]),float(A_[2]); DA=eval(A_[3]); DB=eval(A_[4]); LL=float(A_[5]); STS=eval(A_[6]); random.seed(seed); t0=time.time()
def lift(st): return LL+827-3.8*(362-st) if st<=362 else LL+827-8*(st-362)
def mk(st,da,db,s,yaw,pit):
    # da/db: later hover start of A/B in steps against the current ride; photo step st must be even
    qA=.60167+.001517*da; tA=(96.9+.3*(st-358-da)); aA=1
    if tA>=100: qA+=.001517*(tA-100)/.3; tA-=100; aA=0
    return dict(s=s,lat=0,yaw=yaw,pit=pit,A=(qA,0,aA,tA),B=(.50295+.0017487*db,0,1,31.8+.3*(st-358-db)),C=((.8585+.00424*(st-358))%.9999,lift(st),0,74.7+.35*(st-358)))
combos=[(st,da,db) for st in STS for da in DA for db in DB]; best={}
def an(c,p,n,w0=1):
    cur=fast(mk(*c,*p))[1]
    for i in range(n):
        w=w0*(1-.9*i/n); h=[min(max(p[0]+random.gauss(0,25*w),930),1110),p[1]+random.gauss(0,.04*w),p[2]+random.gauss(0,.03*w)]; f=fast(mk(*c,*h))[1]
        if f>cur or random.random()<math.exp((f-cur)/(30*(1-i/n)+.4)): p,cur=h,f
    return cur,p
random.shuffle(combos)
for c in combos:
    if time.time()-t0>sec*.55: print('cut'); break
    best[c]=an(c,[1055,-.22,.638],250)
for _ in range(6):
    for c in best:
        z=an(c,best[c][1],700,.6); best[c]=max(best[c],z,key=lambda q:q[0])
    if time.time()-t0>sec*.7: break
top=sorted(best,key=lambda c:-best[c][0])
for c in top[:60]:
    if time.time()-t0>sec*.8: break
    z=max(an(c,best[c][1],700,.7),an(c,[1055,-.22,.638],700)); best[c]=max(best[c],z)
top=sorted(best,key=lambda c:-best[c][0])[:14]; H=[(c,[best[c][1][0]+random.gauss(0,a*8),best[c][1][1]+random.gauss(0,a*.01),best[c][1][2]+random.gauss(0,a*.01)]) for c in top for a in [0]+[1]*90]
x=oracle.prun([photo(mk(*c,*p)) for c,p in H],n=1); o={}
for (c,p),a in zip(H,x):
    if c not in o or a['score']>o[c][0]: o[c]=(a['score'],p,a['clr'][:3],a['tot'][:3])
for c in sorted(o,key=lambda c:-o[c][0])[:6]: print('step %d dA %d dB %d'%c,o[c][0],'s %.0f yaw %.3f pit %.3f'%tuple(o[c][1]),*o[c][2:],flush=True)
