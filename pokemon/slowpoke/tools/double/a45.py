# from a state after A3: throw A4 and A5 so that S1 stops at the spot that shows in the photo
from snipe import *
import random
tag,src,seed,secs,T4=sys.argv[1:6]; random.seed(int(seed)); t0=time.time(); T4=int(T4)
b=SB(tag,'r1N_2800.State',secs=int(secs)); b.old=[]
def save(n,**k): b.save(n); L=dict(log=list(b.e.log),**k); pickle.dump(L,open('/srv/bz/s/%s.pk'%n,'wb')); return L
def load(n): L=pickle.load(open('/srv/bz/s/%s.pk'%n,'rb')); b.load(n+'.State',L['log']); return L
best=None; stage4=None
while time.time()-t0<int(secs)-40:
    if stage4 is None or random.random()<.25:
        D=load(src)['D']; s=b.st()
        if D['face']!='1': b.press('C_Left'); b.wait(15)
        s=b.st(); mt=max(D['tA']+46,T4)
        while mt-s['T']>95: b.press('C_Right'); b.wait(16); b.press('C_Left'); b.wait(16); s=b.st()
        t4=(5880+random.uniform(-40,30),-4560+random.uniform(-40,40)); ok,er,s=snipe(b,t4,minT=mt,ld=12,nmax=260,tolx=9,toly=16)
        if not ok: print('miss4'); continue
        b.press('A'); D=dict(D); D['tA']=s['T']; D['face']='1'; D['i1']=4; save(tag+'_4',D=D); stage4=(s['T'],round(s['m'],3),[round(v) for v in t4])
    D=load(tag+'_4')['D']; t5=(random.uniform(5955,6020),random.uniform(-4610,-4540)); ok,er,s=snipe(b,t5,minT=D['tA']+46,ld=random.choice((10,14)),nmax=140,tolx=9,toly=16)
    if not ok: print('miss5',[round(v) for v in er],round(solve(b.e,s,(t5[0],0,t5[1]))[2])); continue
    n0=[a for a,_ in items(b.e)]; b.press('A'); D=dict(D); D['tA']=s['T']; D['i1']=5; L=save(tag+'_try',D=D); T5=s['T']; m5=s['m']
    land,tl,o=b.water(n0,nmax=170); p1=(5250.,-4567.)
    for i in range(400):
        b.step()
        if i%4==0:
            s=b.st(); p=b.slow(s,p1)
            if p and p['z']<-3500: p1=(p['x'],p['z'])
    d=math.hypot((p1[0]-5826)/1.0,(p1[1]+4480)/1.8); print(stage4,'A5',T5,round(m5,3),[round(v) for v in t5],'rest',land and [round(v) for v in land],'S1 ends',[round(v) for v in p1],'off',round(d),flush=True)
    if best is None or d<best: best=d; D['p1']=p1; L['D']=D; pickle.dump(L,open('%s_ok.pk'%tag,'wb')); os.system('cp /srv/bz/w/%s_try.State /srv/bz/w/%s_ok.State'%(tag,tag))
    if d<9: break
b.e.close()
