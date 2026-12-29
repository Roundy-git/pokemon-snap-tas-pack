# throw apples/pester balls at the right Pidgey over and over with random aim, look for unusually deep dips
from pg import *
import random
seed=int(sys.argv[1]); random.seed(seed); O={0x8020a9e8:'a',0x8020c838:'c',0x8020e6b8:'e'}; T=pickle.load(open('tr.p','rb'))
from sim import TAB
TR=[]; t0=time.time(); e=Biz('h%d'%seed,secs=100); trg={'e':597,'c':751,'a':851}; LOG=[]
st=[('/srv/bz/w/X3_1250.State',1250),('/srv/bz/w/X3_1380.State',1380)]
def cur():
    g=[e.rf(0x80382C1C+4*i) for i in range(3)]; E=cam(e)[0]; d=(g[0]-E[0],g[1]-E[1]+100,g[2]-E[2]); return E,math.atan2(d[0],d[2]),math.atan2(d[1],math.hypot(d[0],d[2]))
while time.time()-t0<72:
    f,n=random.choice(st); e.load(f); e.c={}; k=random.choice('eeeca'); off=[random.gauss(0,25) for _ in range(3)]; pz=random.random()<float(sys.argv[2]); hits=[]; trace=[]; dmin={'a':0,'c':0,'e':0}; end={}; last={x:0 for x in 'ace'}; lead=random.uniform(4,40); thr=[]; cool=0; stp=0; pstart=None; paused=0; N0=n; tk0=tick(e); rec=[]
    lim=n+(330 if n<1300 else 230)
    while n<lim:
        n+=1; b=''; x=y=0
        if n%2==0 or cool==0:
            e.c={}; S={O[p['obj']]:p for p in pokes(e,(16,)) if p['obj'] in O}; E,cy,cp=cur()
            tk=tick(e)-tk0+N0
            for q,p in S.items():
                i=int(tk-trg[q]); best=min((abs(p['P'][0]-TAB[q][j][0][0])+abs(p['P'][2]-TAB[q][j][0][2]),j) for j in range(max(0,i-4),i+5) if j in TAB[q]) if i>4 else (9,0)
                if best[0]<3: trace.append((n,q,round(p['P'][1]-TAB[q][best[1]][0][1],1),best[1],[round(v) for v in p['P']]));d=p['P'][1]-TAB[q][best[1]][0][1]; dmin[q]=min(dmin[q],d); last[q]=d
            o=e.w(0x8004A9E8+16)
            while o>>24==0x80: trace.append((n,'item',[round(v) for v in pos(e,e.w(o+0x48))[0]])); o=e.w(o+4)
            if k not in S: break
            P=S[k]['P']; D=[P[j]+off[j]+(20 if j==1 else 0)-E[j] for j in range(3)]; h=math.hypot(D[0],D[2]); ty=math.atan2(D[0],D[2]); tp=math.atan2(D[1]+.012*h*h*.02,h)
            ey=(ty-cy+math.pi)%(2*math.pi)-math.pi; ep=tp-cp; sx=max(-70,min(70,-ey*250)); sy=max(-70,min(70,ep*250))
        x,y=sx,sy
        if cool>0: cool-=1
        elif abs(ey)<.12 and abs(ep)<.12 and h<900: b=random.choice(['A','A','B']); cool=47; stp=2; thr.append((n,b)); bb=b
        if stp>0: b=bb; stp-=1
        if pz and thr and not paused and random.random()<.03: paused=1; ps=n
        if paused==1: b='Start' if n<ps+3 else ''; 
        if paused==1 and n>ps+40: b='Start'; paused=2 if n>ps+42 else 1
        e.step(b,int(x),int(y))
    TR.append((n,list(trace))); LOG.append((round(min(dmin.values()),1),{q:round(v,1) for q,v in dmin.items()},{q:round(v,1) for q,v in last.items()},k,thr[:6],pz and paused))
LOG0=list(LOG); LOG.sort(key=lambda r:r[0]); print(seed,len(LOG),*LOG[:4],'| not back:',[l for l in LOG if any(abs(v)>6 for v in l[2].values())][:4],sep='\n  '); e.close(); pickle.dump((LOG0,TR),open('hitT_%d.p'%seed,'wb'))
