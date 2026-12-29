from g import *; import random
k=int(sys.argv[1]); secs=float(sys.argv[2]); e=Biz('j%d'%k); OB=2149473968
for _ in range(10): e.step()
if k==0 and not os.path.exists('/srv/bz/w/v5L.State'):
    e.load('/srv/bz/w/vb5.State')
    for b,x,y in P((40,),(3,'C_Right'),(170,),(3,'C_Left'),(20,)): e.step(b,x,y)
    e.save('/srv/bz/w/v5L.State.tmp'); os.rename('/srv/bz/w/v5L.State.tmp','/srv/bz/w/v5L.State')
while not os.path.exists('/srv/bz/w/v5L.State'): time.sleep(.5)
rng=random.Random(int(time.time()*1000)+k); t0=time.time(); out=[]; n=0
while time.time()-t0<secs:
    m=rng.choice([1,1,2,2,3]); ts=sorted(rng.sample(range(2,640),m)); ok=all(b-a>=50 for a,b in zip(ts,ts[1:]))
    if not ok: continue
    pl={t:rng.choice('AB') for t in ts}
    e.load('/srv/bz/w/v5L.State'); i=0; log=[]; ps=None
    while True:
        b=next((q for t,q in pl.items() if t<=i<t+3),''); e.step(b); i+=1
        if i%2==0:
            T=e.w(0x80040CF4); s=e.w(0x80040F40); ob=e.rd(OB+0x4c,8); t=struct.unpack('>f',ob[:4])[0]; fl=ob[7]
            log.append((T,s,round(t,2),fl))
            if T>=3192: break
    out.append((pl,log)); n+=1
pickle.dump(out,open('j1_%d_%d.p'%(k,int(t0)),'wb')); print(k,n,'runs'); e.close()
