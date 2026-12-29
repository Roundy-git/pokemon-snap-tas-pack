from bot import *
# all keys (time and speed) of track lines, blocks 3..6, plus bit-exact step log
M=0x80366BA4; import threading
w=int(sys.argv[1]); e=Biz('sk%d'%w,secs=80); e.step(); K={}; LG=[]
b=w; e.load('/srv/bz/w/R_b%d.State'%b); e.step(); e.step()
while True:
    e.step('' if w!=4 else ('R' if (e.n//40)%2 else ''),0,0); 
    bl=e.w(M+8)
    if not bl or e.w(bl)!=b: break
    uv=e.w(bl+0x14); cp=e.w(bl+0x18); at=e.w(uv+0x4c); row=[e.w(0x80040CF4)]+[e.w(M+4*i) for i in range(2)]+[at]
    for j in(0,1):
        d=e.w(cp+4*(j+1)); a=e.w(d+0x6c); row+=[e.w(d+0x74),e.w(d+0x78),e.w(d+0x7c),e.w(d+0x40)]
        while a>>24==0x80:
            k=e.rd(a+4,2); 
            if k[0] in(4,8): row+=[k[0],e.w(a+0xc)]
            if k[0] in(4,8):
                v=[e.w(a+8+4*i) for i in range(6)]; K.setdefault((b,j,k[0],k[1],v[0],v[2],v[3],v[4],v[5]),(e.rf(uv+0x4c),e.rf(a+0xc),[e.rf(a+8+4*i) for i in range(6)]))
            a=e.w(a)
    LG.append(row)
for k in K: print(k[:4],[round(x,6) if not isinstance(x,list) else [round(y,6) for y in x] for x in K[k]])
print(LG[5]); print([hex(e.w(M+4*i)) for i in range(16)])
pickle.dump((K,LG),open('sk%d.p'%w,'wb')); e.close()
