from g import *; import random
k=int(sys.argv[1]); secs=float(sys.argv[2]); e=Biz('k%d'%k); OB=2149473968
for _ in range(10): e.step()
if k==0 and not os.path.exists('/srv/bz/w/v5M.State'):
    e.load('/srv/bz/w/v5L.State')
    for _ in range(218): e.step()
    print(k,'saved T',e.w(0x80040CF4)); e.save('/srv/bz/w/v5M.tmp'); os.rename('/srv/bz/w/v5M.tmp','/srv/bz/w/v5M.State')
while not os.path.exists('/srv/bz/w/v5M.State'): time.sleep(.5)
rng=random.Random(int(time.time()*1000)+k); t0=time.time(); out=[]; n=0
fn='j2_%d_%d.p'%(k,int(t0))
while time.time()-t0<secs:
    t1=rng.randrange(0,200); pl={t1:rng.choice('BBBA')}
    if rng.random()<.5: 
        t2=t1+rng.randrange(48,150)
        if t2<215: pl[t2]=rng.choice('BBBA')
    e.load('/srv/bz/w/v5M.State'); i=0; log=[]
    while True:
        b=next((q for t,q in pl.items() if t<=i<t+3),''); e.step(b); i+=1
        if i%2==0:
            a=e.rd(0x80040CF0,8) if 0 else None
            T=e.w(0x80040CF4)
            if T>=2700: 
                s=e.w(0x80040F40); ob=e.rd(OB+0x4c,8); log.append((T,s,round(struct.unpack('>f',ob[:4])[0],2),ob[7]))
            if T>=2952: break
    out.append((pl,log)); n+=1
pickle.dump(out,open(fn,'wb')); print(k,n,'runs',i); e.close()
