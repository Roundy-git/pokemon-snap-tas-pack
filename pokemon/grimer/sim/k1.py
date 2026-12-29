# close to the throw point: steer by turns until Grimer 3 (walking or idle) is at a good spot facing the camera, then throw ball 1 at once
from p6 import *; import random
srcs,tag,seed,lim=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.pair=True; S=[(s,pickle.load(open(s+'.p','rb'))) for s in srcs]; nt=0; cnt={}; Pd=float(os.environ.get('PD','1.17')); Pm=float(os.environ.get('PM','1.245'))
def add(k): cnt[k]=cnt.get(k,0)+1
def fut(n):
    s=c.st[3]; x,z,y=c.pose(3)
    if s[0]!=1: return x,z,y
    v=VS[0]; return x+v*n*math.sin(y),z+v*n*math.cos(y),y
VS=[0.]; HI=[]
while time.time()-t<lim:
    nt+=1; nm,s=random.choice(S); c.load(s); c.pend=0; f=random.choice((.02,.05,.1,.2)); off=0; L=c.look
    if c.p()<Pd-.004:
        c.look=lambda:None; Pe=Pd+random.uniform(-.01,.012)
        while c.p()<Pe:
            if off>0: off-=1; c.step(raw=True)
            elif random.random()<f: off=random.randint(1,10)
            else: c.step('R',raw=True)
        c.look=L; c.st={}; c.pv={}; c.DV={}; c.DS={}; c.ref={}; c.look(); c.sn=0; c.save('d')
    for b,h in ((1,-150),(2,-200)):
        if (F1 if b==1 else F2)(*c.pose(b)[:2])<h: break
    else: b=0
    if b: add('bad%d'%b); continue
    p=P5(c,W=random.choice((400,700)),H=random.choice((16,22)),skill=random.choice((.7,.8,.9)),nmax=1,lamn=1.,lamr=.02); T0=c.T(); pr=None; bestf=-999; T1=T0+random.randint(160,480)
    while c.p()<Pm and time.time()-t<lim+15 and c.T()<T0+900:
        T1=T1 if T1>c.T()+18 else c.T()+random.randint(120,260); p.Tend={1:T1,2:T1,3:T1}
        a=p.plan()[0][0]; p.turn(a if a>=0 else 0); x,z,y=c.pose(3); f1,f2=F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2])
        if pr and c.st[3][0]==1 and pr[0]==c.st[3][2]: VS[0]=math.hypot(x-pr[1],z-pr[2])/max(1,c.T()-pr[3])
        pr=(c.st[3][2],x,z,c.T()); q=fut(45 if c.st[3][0]==1 else 0); fz=F3(*q); bestf=max(bestf,fz)
        if c.p()>=1.19 and F3p(*q[:2])>-62 and fz>-110 and min(f1,f2)>-125 and f1+f2>-190:
            print(nt,nm,'TRIG',info(c),'fut',[round(v,2) for v in q],'F %.0f %.0f %.0f'%(f1,f2,fz),'v%.2f'%VS[0],'%.0fs'%(time.time()-t),flush=True); add('trig'); n0=len(c.ev); U=c.save('tr')
            r=shoot(c,p,3,verbose=0)
            if r:
                while c.T()<r+3: c.step(raw=True)
                h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; fs=[F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2]),F3(*c.pose(3))]
                if h:
                    add('hit'); print('   HIT',h[0][0],info(c),[round(v) for v in fs],flush=True)
                    if fs[2]>-110: pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb')); add('SAVED'); break
            else: add('nothrow')
            c.load(U)
    if 1: print(nt,nm,info(c),'best f3 %.0f'%bestf,p.best,cnt,'%.0fs'%(time.time()-t),flush=True)
print('tries',nt,cnt); c.e.close()
