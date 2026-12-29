from snipe import *
import random
tag,src,seed,secs=sys.argv[1:5]; random.seed(int(seed)); t0=time.time(); b=SB(tag,'r1N_2800.State',secs=int(secs)); b.old=[]
def save(n,**k): b.save(n); L=dict(log=list(b.e.log),**k); pickle.dump(L,open('/srv/bz/s/%s.pk'%n,'wb')); return L
def load(n): L=pickle.load(open('/srv/bz/s/%s.pk'%n,'rb')); b.load(n+'.State',L['log']); return L
best=None
while time.time()-t0<int(secs)-25:
    D=load(src)['D']; t5=(random.uniform(6040,6100),random.uniform(-4570,-4500)); ok,er,s=snipe(b,t5,minT=D['tA']+46,ld=random.choice((10,14)),nmax=140,tolx=9,toly=16)
    if not ok: print('miss5',[round(v) for v in er]); continue
    n0=[a for a,_ in items(b.e)]; b.press('A'); D=dict(D); D['tA']=s['T']; D['i1']=5; L=save(tag+'_try',D=D); T5=s['T']; m5=s['m']
    land,tl,o=b.water(n0,nmax=170); p1=(5250,-4567); tl_=[]; lk=None
    for i in range(560):
        b.step()
        if i%4==0:
            s=b.st(); p=b.slow(s,p1)
            if p and p['z']<-3500:
                p1=(p['x'],p['z'])
                if p['k']!=lk: lk=p['k']; tl_.append((s['T'],hex(lk)[-5:],round(p['x']),round(p['z']),round(p['yaw'],2)))
    d=math.hypot((p1[0]-5920),(p1[1]+4455)/1.5); print('A5',T5,round(m5,3),[round(v) for v in t5],'rest',land and [round(v) for v in land],'S1 ends',[round(v) for v in p1],'off',round(d),tl_[-5:],flush=True)
    if best is None or d<best: best=d; D['p1']=p1; L['D']=D; L['tl']=tl_; pickle.dump(L,open('%s_ok.pk'%tag,'wb')); os.system('cp /srv/bz/w/%s_try.State /srv/bz/w/%s_ok.State'%(tag,tag))
    if d<14: break
b.e.close()
