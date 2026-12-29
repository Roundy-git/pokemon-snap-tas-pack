from g import *
# systematic: first ball lands inside the spray, second (optional) after it
k=int(sys.argv[1]); n=int(sys.argv[2]); secs=float(sys.argv[3]); e=Biz('l%d'%k); OB=2149473968
for _ in range(10): e.step()
t0=time.time(); out=[]; done=set()
for f in __import__('glob').glob('j3_*.p'):
    for pl,_ in pickle.load(open(f,'rb')): done.add(tuple(sorted(pl.items())))
def go(i,Tend,pl,log):
    while True:
        b=next((q for t,q in pl.items() if t<=i<t+3),''); e.step(b); i+=1
        if i%2==0:
            T=e.w(0x80040CF4)
            if T>=2700: s=e.w(0x80040F40); ob=e.rd(OB+0x4c,8); log.append((T,s,round(struct.unpack('>f',ob[:4])[0],2),ob[7]))
            if T>=Tend: return i
for t1 in list(range(0,132,2))[k::n]:
    if time.time()-t0>secs: break
    if ((t1,'B'),) in done: continue
    e.load('/srv/bz/w/v5M.State'); L0=[]; i=go(0,2868,{t1:'B'},L0); e.save('/srv/bz/w/tmp_%d.State'%k)
    for p2 in ({},{i+1:'B'}):
        if p2: e.load('/srv/bz/w/tmp_%d.State'%k)
        L1=list(L0); go(i,2952,p2,L1); out.append(({t1:'B',**p2},L1))
pickle.dump(out,open('j3_%d_%d.p'%(k,int(t0)),'wb')); print(k,len(out),'runs'); e.close()
