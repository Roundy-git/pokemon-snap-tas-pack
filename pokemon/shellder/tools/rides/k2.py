from B import *
# k2.py m1 m2 name : dash released m1 inputs from input 1000 (before the Shellders appear) and m2 steps right after they appear (q 1.005), then dash until q 1.4128
m1,m2,nm=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
I=list(pickle.load(open('/tmp/cl/st/S0.root','rb'))); e=Biz('k2'+nm,secs=110); e.step(); e.load('/srv/st/S0R.State'); e.c={}; Ts=None
while True:
    b='' if 1000<=len(I)<1000+m1 else 'R'
    if len(I)>940:
        c=cart(e); q=c['blk']+c['p']; T=c['T']
        if Ts is None and q>=1.005: Ts=T; tq=q
        if Ts is not None and T-Ts<m2: b=''
        if q>=1.4128: break
    e.step(b); I.append((b,0,0))
c=cart(e); e.save('/srv/st/%s.State'%nm); pickle.dump(I,open('st/%s.root'%nm,'wb')); print(nm,len(I),c['T'],'q %.5f'%(c['blk']+c['p']),c['lat'],'from',Ts,round(tq,5)); e.close()
