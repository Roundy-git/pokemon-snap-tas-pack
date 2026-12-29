from L import *
k=sys.argv[1]; e=Biz('r'+k,secs=300); e.step(); e.load('/srv/st/t2600.State'); R=[]
t0=time.time()
for f in range(700):
    c=cart(e); R.append((f,c,[m for m in pokes(e,(91,90,1020))],e.w(0x80040F40)))
    if c['blk']>=5 and c['p']>.4 or time.time()-t0>85: break
    b='R' if k[0]=='R' else ''
    if f==0 and k[1]!='0': b='C_Left' if k[1]=='L' else 'C_Right'
    e.step(b)
pickle.dump(R,open('/tmp/cl/rail_%s.p'%k,'wb')); e.close()
