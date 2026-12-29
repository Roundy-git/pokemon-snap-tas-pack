# fixed-horizon steering, restarted with random settings; keeps every end where Grimer 3 idles facing the camera
from p6 import *; import random
srcs,tag,seed,lim=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.pair=True; S=[pickle.load(open(s+'.p','rb')) for s in srcs]; nt=0; got=0; best=-999
while time.time()-t<lim:
    nt+=1; k=random.randrange(len(S)); c.load(S[k]); c.pend=0; p=P5(c,W=random.choice((250,400,700)),H=random.choice((14,18,22)),skill=random.choice((.7,.8,.9)),nmax=1,lamn=random.uniform(0,4),lamr=.02); T1=c.T()+random.randint(500,1100); lastk=None; E0=None
    while time.time()-t<lim+15 and c.T()<T1+60 and c.p()<1.135:
        left=T1-c.T(); TT=max(T1,c.T()+20); p.Tend={1:TT,2:TT,3:TT}; a=p.plan()[0][0]; p.turn(a if a>=0 else 0); s=c.st[3]; f=F3(*c.pose(3))
        if left<250 and sum(p.best.values())<-420: break
        if s[0]==0 and lastk!=s[2]:
            lastk=s[2]; f1,f2=F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2])
            if f>-95 and f1>-110 and f2>-130:
                got+=1; pickle.dump(c.save('g%d'%got),open('%s_g%d.p'%(tag,got),'wb')); print('GOT',got,'sum %.0f'%(f1+f2+f),'F %.0f %.0f %.0f'%(f1,f2,f),info(c),'left',s[2]+72-c.T(),'%.0fs'%(time.time()-t),flush=True); break
    else: pass
    if nt%3==0: print('try',nt,info(c),'F %.0f'%F3(*c.pose(3)),{k:round(v) for k,v in p.best.items()},'%.0fs'%(time.time()-t),flush=True)
print('tries',nt,'got',got); c.e.close()
