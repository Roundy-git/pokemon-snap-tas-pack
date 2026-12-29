from bot import *
M=0x80366BA4; e=Biz('ao',secs=80); e.step(); K={}
for b in (3,4,5):
    e.load('/srv/bz/w/R_b%d.State'%b); e.step()
    while True:
        for i in range(3): e.step('R')
        bl=e.w(M+8)
        if e.w(bl)!=b: break
        uv=e.w(bl+0x14); cp=e.w(bl+0x18); at=e.rf(uv+0x4c)
        for j in(0,1):
            a=e.w(e.w(cp+4*(j+1))+0x6c)
            while a>>24==0x80:
                k=e.rd(a+4,2)
                if k[0]==4:
                    v=[e.rf(a+8+4*i) for i in range(6)]; K.setdefault((b,j,round(at-v[1])),(k[1],v[0],v[2],v[3],v[4],v[5],e.w(a+0x20)))
                a=e.w(a)
for k in sorted(K): print(k,K[k])
pickle.dump(K,open('keys.p','wb')); e.close()
