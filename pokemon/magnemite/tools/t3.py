from lib2 import *
e=Biz('t3'); e.load(S+'pair.State'); PH=0x800B0598
for _ in range(4): e.step()
s=st(e); print(s)
ph0=e.rd(PH,0x3a0*12)
for i in range(40):
    e.step('Z' + (' A' if 24<=i<27 else ''))
    if i in(5,12,20,25): 
        s=st(e); print(i,s['yaw'],s['pit'],[ (e.w(m['ud']+128)==0x8015e8c0) for m in raw(e).values()])
e.shot(S+'t3.png')
p=e.rd(PH,0x3a0*12)
for j in range(12):
    r=p[j*0x3a0:(j+1)*0x3a0]
    if r!=ph0[j*0x3a0:(j+1)*0x3a0]:
        print('photo',j,r[:0x20].hex()); open('ph0.bin','wb').write(r)
        for i in range(12): print(r[0x20+24*i:0x24+24*i].hex(),struct.unpack('>5f',r[0x24+24*i:0x38+24*i]))
        print(r[0x140:0x3a0].hex())
print(hex(e.w(0x800B0598)))
e.close()
