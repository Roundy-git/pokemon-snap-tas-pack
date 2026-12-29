from B import *
import pickle,time
w=int(sys.argv[1]); N=int(sys.argv[2]); L=lines(); e=Biz('t3_%d'%w,secs=112); e.step(); R=[]; t0=time.time()
for P in range(36+w,130,N):
    if time.time()-t0>95: break
    e.load('/srv/bz/w/M8000.State'); seq=L[8000:8109]+[('',0,0)]*0
    seq=L[8000:8068]+[("",0,0)]*(P-1)+L[8110:8420]
    a={};
    for i,x in enumerate(seq):
        e.step(*x)
        if i>66+P+30:
            n=e.w(0x802D3848)
            if n and n not in a: a[n]=e.w(0x80040CF4)
            if n==3: c=cart(e); break
    if len(a)<3: R.append((P,a)); continue
    A,B_,C=a[1],a[2],a[3]; xa=A+60; xb=B_+(120 if B_<xa else 60); nw=1+(A<=C<xa)+(C<xb); xc=C+60*nw
    R.append((P,A,B_-A,C-A,'gaps',xb-xa,xc-xb,'m',round(c['m'],4),c['blk']))
print('\n'.join(map(str,R)),flush=True); e.close()
