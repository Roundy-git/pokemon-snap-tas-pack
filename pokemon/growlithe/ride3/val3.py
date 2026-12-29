# all real photos of the last two rides against simulator + the game's own scorer
from syn import *
for tag,wn in (('m6','m6g'),('n7','n7')):
    X=pickle.load(open('PH_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%wn,'rb').read()); w.nrand=0; Z=[]; z=cpw(w)
    for t in range(60): p=cpw(z); wstep(z,0x2000 if t>5 else 0,0,0); f=cpw(z); VL.photo(C.byref(f),C.byref(p)); Z.append(f)
    R=[]
    for x in X:
        e,at,*_=view_of(x[0]); G_=mons_of(x[0]); m0=next(m for m in G_ if m['anim']==6); z=min(Z,key=lambda z:min(abs(v.at-m0['time']) if v.an==6 else 99 for v in z.v)); R.append(rec(z,map(float,e),map(float,at)))
    Q=prun([x[0] for x in X]+R,n=3); n=len(X); d=[b['score']-a['score'] for a,b in zip(Q[:n],Q[n:])]; print(tag,n,'photos, simulated minus real: ',{k:d.count(k) for k in sorted(set(d))})
