from rl import *
m=sys.argv[1]; e=Biz('a4'+m,secs=110); e.step(); e.load('/srv/bz/w/r294.State'); L=[]; t0=time.time(); n=0
while time.time()-t0<55:
    b=''
    if m=='L' and n<3: b='C_Left'
    if m=='R' and n<3: b='C_Right'
    e.step(b); n+=1
    c=cart(e); L.append((c,pokes(e) if m=='N' and c['blk']<2 else None))
    if c['blk']>=2 or n>1400: break
pickle.dump(L,open('/tmp/r/a4%s.p'%m,'wb')); print(m,n,L[-1][0]); e.close()
