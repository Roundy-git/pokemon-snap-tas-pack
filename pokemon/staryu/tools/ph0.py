from rl import *
import struct
e=Biz('ph0',movie='/srv/bz/w/orig.bk2',secs=300); e.step()
for b in (3,4,5):
    e.load('/srv/bz/w/R_b%d.State'%b); e.step()
    for i in range(300 if b!=5 else 120): e.step()
    for i in range(24): e.step('Z')
    e.step('Z A')
    for i in range(20): e.step('Z')
    P=e.rd(0x800B0598,0x3a0); open('/srv/st/p_b%d.bin'%b,'wb').write(P)
    print(b,P[:0x20].hex(),[ (hex(struct.unpack('>I',P[0x20+24*i:0x24+24*i])[0]),[round(v,2) for v in struct.unpack('>5f',P[0x24+24*i:0x38+24*i])]) for i in range(6)])
    c=cart(e); print(c['blk'],c['p'],c['lat'],c['eye'])
    if b==4: open('/srv/st/ram4.bin','wb').write(b''.join(bytes(e.rd(0x80000000+q,0x8000)) for q in range(0,0x400000,0x8000)))
for a in (0x800AE744,0x800AE6E4): print(hex(a),e.rd(a,0xc0).hex())
a=0x800AD4B8
for i in range(105):
    pid=e.w(a+12*i); sub=e.w(a+12*i+4); n=e.w(a+12*i+8)
    if pid==120 or i<2: print(i,hex(pid),hex(sub),hex(n),[ (hex(e.w(sub+8*j+4)),e.rf(sub+8*j)) for j in range(4)])
e.close()
