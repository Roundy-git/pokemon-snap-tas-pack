from B import *
# k1.py st m name : R released for m inputs from input st, then R until q 1.4128
st,m,nm=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
I=list(pickle.load(open('/tmp/cl/st/S0.root','rb'))); e=Biz('k1'+nm,secs=110); e.step(); e.load('/srv/st/S0R.State'); e.c={}
while True:
    b='' if st<=len(I)<st+m else 'R'; e.step(b); I.append((b,0,0))
    if len(I)>=st+m:
        c=cart(e)
        if c['blk']+c['p']>=1.4128: break
    if len(I)%200==0: c=cart(e); print(len(I),c['T'],round(c['blk']+c['p'],3))
c=cart(e); e.save('/srv/st/%s.State'%nm); pickle.dump(I,open('st/%s.root'%nm,'wb')); print(nm,len(I),c['T'],c['blk'],c['p'],c['lat'],c['eye']); e.close()
