# any odd drop? random items at the three Pidgeys over their WHOLE flight, with and without R held / pausing; compares with the untouched path
from pg import *
import random
from sim import TAB
seed=int(sys.argv[1]); random.seed(seed); O={0x8020a9e8:'a',0x8020c838:'c',0x8020e6b8:'e'}; t0=time.time(); e=Biz('q%d'%seed,secs=62); LOG=[]
ST=[('/srv/bz/w/p590.State',590,980),('/srv/bz/w/X3_1440.State',1440,1800)][seed%2]
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return E,math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
KN={'e':597,'c':751,'a':851}
while time.time()-t0<44:
    f,n,end=ST; e.load(f); e.c={}; R=seed%4==0 and random.random()<.6; pz=random.random()<.3; tr={} if n<600 else dict(KN); tk0=tick(e); N0=n; cool=0; stp=0; thr=[]; dm={}; last={}; seen=[]; sx=sy=0; bb=''; k='e' if n<600 else random.choice('eec'); pst=0; go=0
    while n<end and time.time()-t0<50:
        n+=1; b=''
        if n%3==0:
            e.c={}; S={O[p['obj']]:p for p in pokes(e,(16,)) if p['obj'] in O}; E,cy,cp=cur(); tk=tick(e)-tk0+N0
            for q,p in S.items():
                if q not in tr and p['hdr']==0x802ccfc0: tr[q]=tk
                if q in tr:
                    i=tk-tr[q]; c=[(abs(p['P'][0]-TAB[q][j][0][0])+abs(p['P'][2]-TAB[q][j][0][2]),j) for j in range(max(0,i-5),i+6) if j in TAB[q]]
                    if not c or i>1000+(110 if q=='e' else 0)-10: 
                        seen.append((n,q,[round(v) for v in p['P']])); continue
                    m=min(c); d=p['P'][1]-TAB[q][m[1]][0][1]
                    if m[0]<40: last[q]=d; dm[q]=min(dm.get(q,(0,))[0:1][0],d),n if d<dm.get(q,(0,))[0] else dm.get(q,(0,n))[1]
                    else: seen.append((n,q,'offpath',round(m[0]),[round(v) for v in p['P']]))
            if k in S and k in tr:
                P=S[k]['P']; D=[P[j]-E[j]+(37 if j==1 else 0)+random.gauss(0,12) for j in range(3)]; h=math.hypot(D[0],D[2]); ey=(math.atan2(D[0],D[2])-cy+math.pi)%(2*math.pi)-math.pi; ep=math.atan2(D[1]+.00024*h*h,h)-cp; sx=max(-80,min(80,-ey*250)); sy=max(-80,min(80,ep*250)); go=abs(ey)<.15 and abs(ep)<.15 and h<900
        if cool>0: cool-=1
        elif go: bb=random.choice('AAB'); cool=46; stp=2; thr.append((n,bb))
        if stp>0: b=bb; stp-=1
        if pz and thr and pst==0 and random.random()<.02: pst=n
        if pst>0 and n<=pst+44: b='Start' if n<pst+3 or n>pst+41 else ''
        if R and not b: b='R'
        e.step(b,int(sx),int(sy))
    LOG.append(({q:(round(v[0],1),v[1]) for q,v in dm.items()},{q:round(v,1) for q,v in last.items()},R,pz and pst,thr[:9],[s for s in seen if 'offpath' in s][:3],seen[-2:]))
print(seed,len(LOG)); [print(' ',*l,sep=' | ') for l in LOG]; pickle.dump(LOG,open('hit5_%d.p'%seed,'wb')); e.close()
