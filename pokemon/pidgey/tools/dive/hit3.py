# throw apples into the gap between the middle and right Pidgeys at their gust spots, log how deep both dive
from pg import *
import random
seed=int(sys.argv[1]); random.seed(seed); O={0x8020a9e8:'a',0x8020c838:'c',0x8020e6b8:'e'}
from sim import TAB
t0=time.time(); e=Biz('n%d'%seed,secs=100); trg={'e':597,'c':751,'a':851}; LOG=[]; Y0={'c':250,'e':250}
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
while time.time()-t0<43:
    e.load('/srv/bz/w/D1_1440.State'); e.c={}; ty=random.gauss(1.62,.07); tp=random.gauss(.71,.05); tf=random.randint(1548,1572); n=1440; inp=[]; tr=[]; thr=[]; sx=sy=0; k=0
    while n<1690:
        n+=1; b=''
        if n<=tf+60 and n%2==0:
            e.c={}; cy,cp=cur(); ey=(ty-cy+math.pi)%(2*math.pi)-math.pi; ep=tp-cp; sx=max(-70,min(70,-ey*250)); sy=max(-70,min(70,ep*250))
        if n>tf+60: sx=sy=0
        if tf<=n<tf+2 or tf+48<=n<tf+50: b='A'
        if n==tf: thr.append((n,round(cy,3),round(cp,3)))
        e.step(b,int(sx),int(sy)); inp.append((b,int(sx),int(sy)))
        if n>tf+8 and n%3==0:
            e.c={}; S={O[p['obj']]:p['P'][1] for p in pokes(e,(16,)) if p['obj'] in O}; tr.append((n,round(S.get('c',999)-250),round(S.get('e',999)-250)))
    m=min(tr,key=lambda r:r[1]+r[2]); LOG.append((m,thr,round(ty,3),round(tp,3),tr,inp))
LOG.sort(key=lambda r:r[0][1]+r[0][2]); print(seed,len(LOG),*[l[:4] for l in LOG[:4]],sep='\n  '); pickle.dump(LOG,open('hit3_%d.p'%seed,'wb')); e.close()
