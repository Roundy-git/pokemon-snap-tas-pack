# from the last-step state: let Grimer 3 idle once more while stalling with turns, then ball 1 during the planned walk (late start, little track used)
import sys,json; AR=sys.argv[:]
from rt import *; import random
src,tag,seed,lim=AR[1],AR[2],int(AR[3]),float(AR[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.pair=True; S=pickle.load(open(src+'.p','rb')); J=json.load(open(src+'.json')); ch=J[1][-1]; win=J[3]; c.load(S); q0=c.pose(3); Td=c.next(3); print(info(c),'Td',Td,'path',ch,'win',win,flush=True); p=P5(c,W=250,H=14,skill=.8,nmax=1,lamn=1.,lamr=.02,wt={3:0.}); cnt={}; nt=0
def add(k): cnt[k]=cnt.get(k,0)+1
def turn(a):
    for j in range(16): c.step('R' if (a and j<2) else '')
def path(Td):
    s=c.st[3]
    if s[0]!=1 or s[2]<Td-4: return None
    n=max(1,c.T()-s[2]+1); q=c.pose(3); L=[]
    for k in range(3):
        w=W(q0,k,min(n,144))[1]; L.append((math.hypot(w[0]-q[0],w[1]-q[1])+25*abs((w[2]-q[2]+math.pi)%6.28319-math.pi),k))
    return min(L)[1]
def g(b):
    s=c.st[b]; q=c.pose(b) if s[0]!=1 else p.cur(b)[1]; return (F1,F2)[b-1](*q[:2])
idle=[]
while time.time()-t<lim:
    nt+=1
    if len(idle)<4 and (not idle or random.random()<.3):
        c.load(S); c.sn=0
        while c.T()<Td+4: turn(random.random()<.5)
        for _ in range(4): c.step('')if c.sn%16 else None
        if c.st[3][0]!=0: add('left'); continue
        while c.sn%16: c.step('')
        if min(g(1),g(2))<-120: add('bad12'); continue
        idle.append(c.save('i%d'%nt)); print('idle again',info(c),'%.0f %.0f'%(g(1),g(2)),'%.0fs'%(time.time()-t),flush=True)
    c.load(random.choice(idle)); c.sn=0; T2=c.next(3)
    while c.T()<T2-30: turn(random.random()<.5)
    for _ in range(random.randint(0,12)): c.step('R' if random.random()<.3 else '',raw=True)
    n0=len(c.ev); r=shoot(c,p,3,verbose=0,tmin=T2+win[0]+2,maxn=70)
    if not r or r>T2+win[1]+3: add('late' if r else 'nothrow'); continue
    while c.T()<T2+14: c.step(raw=True)
    x=path(T2)
    if x!=ch: add('p%s'%x); continue
    while c.T()<r+3: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]; fs=[g(1),g(2),F3(*c.pose(3))]
    if not h: add('miss'); continue
    print('   HIT',h[0][0],info(c),[round(v) for v in fs],'%.0fs'%(time.time()-t),flush=True); add('hit')
    if fs[2]>-85: pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
print(nt,cnt); c.e.close()
