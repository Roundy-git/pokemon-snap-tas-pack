from bot import *
M=0x80366BA4
e=Biz('ao',secs=60); e.step()
for b in (4,5):
    e.load('/srv/bz/w/R_b%d.State'%b); e.step()
    for k in range(5):
        for i in range(60): e.step()
        bl=e.w(M+8); uv=e.w(bl+0x14); cp=e.w(bl+0x18); print(b,'p',e.rf(M),'uvtime',e.rf(uv+0x4c))
        for j in(0,1):
            d=e.w(cp+4*(j+1)); a=e.w(d+0x6c); print('  dobj pos',[round(e.rf(d+0x1c+4*i),1) for i in range(3)],'dt?',[e.rf(d+0x74),e.rf(d+0x78)])
            while a>>24==0x80:
                print('   ',e.rd(a+4,2).hex(),[round(e.rf(a+8+4*i),5) for i in range(6)],hex(e.w(a+0x20))); a=e.w(a)
e.close()
