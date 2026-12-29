# dash closer with random R gaps while Grimer 3 keeps idling in place, then throw ball 1
from p6 import *; import random
srcs,tag,seed,lim=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); random.seed(seed); t=time.time()
c=C3(tag,GO); c.pair=True; c.pend=0; p=P5(c,W=300,H=14,skill=.8,nmax=1); LOOK=c.look; nt=0; cnt={}
def G(b): return [q for q in pokes(c.e) if q['beh']==b][0]
S=[pickle.load(open(s+'.p','rb')) for s in srcs]
while time.time()-t<lim:
    nt+=1; k=random.randrange(len(S)); c.look=LOOK; c.load(S[k]); q0=c.pose(3); c.look=lambda:None; Pe=random.uniform(1.165,1.205); off=0; f=random.choice((.02,.05,.1,.2)); ok=True; i=0
    while c.p()<Pe:
        i+=1
        if off>0: off-=1; c.step(raw=True)
        elif random.random()<f: off=random.randint(1,10)
        else: c.step('R',raw=True)
        if i%10==0:
            q=G(3)
            if F3(q['x']+(500 if c.p()>=1 else 0),q['z']+(4000 if c.p()>=1 else 0),q['yaw'])<-190 : ok=False; break
    if not ok: cnt['left']=cnt.get('left',0)+1; continue
    c.look=LOOK; c.st={}; c.pv={}; c.DV={}; c.DS={}; c.ref={}; c.look(); n0=len(c.ev); f1,f2=F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2])
    if c.st[3][0]!=0 or min(f1,f2)<-200: cnt['bad']=cnt.get('bad',0)+1; continue
    print(nt,'arrived',info(c),'cam %.2f'%view(c.e)[1],'F %.0f %.0f %.0f'%(f1,f2,F3(*c.pose(3))),'%.0fs'%(time.time()-t),flush=True); c.sn=0; pickle.dump(c.save('ar%d'%nt),open('%s_ar%d.p'%(tag,nt),'wb'))
    r=shoot(c,p,3,verbose=0)
    if not r: cnt['nothrow']=cnt.get('nothrow',0)+1; continue
    while c.T()<r+3: c.step(raw=True)
    h=[e for e in c.ev[n0:] if e[1]==3 and e[2]==3]
    if not h: cnt['miss']=cnt.get('miss',0)+1; continue
    fs=[F1(*c.pose(1)[:2]),F2(*c.pose(2)[:2]),F3(*c.pose(3))]; print('   HIT',h[0][0],'p%.4f'%c.p(),info(c)[16:],[round(v) for v in fs],flush=True)
    if fs[2]>-190: pickle.dump(c.save('k%d'%nt),open('%s_%d.p'%(tag,nt),'wb'))
print('tries',nt,cnt); c.e.close()
