from lib2 import *
e=Biz('t5'); e.load(S+'fwd.State')
for i in range(4): e.step()
PH=0x800B0598; ph0=e.rd(PH,0x3a0*12)
e.step('A')
for i in range(1,150):
    b=''
    if i==96: b='B'
    if i>=97: b='Z'
    if i>=112 and (i//2)%2==0: b+=' A'
    e.step(b)
    if i>=94: print(i,e.w(0x80040CF4),e.w(0x80040CF8),[row(e,m) for m in raw(e).values()],[q['pos'] for q in items(e)])
p=e.rd(PH,0x3a0*12)
for j in range(12):
    r=p[j*0x3a0:(j+1)*0x3a0]
    if r!=ph0[j*0x3a0:(j+1)*0x3a0]: print('photo',j,r[:4].hex(),[ (r[0x20+24*i:0x24+24*i].hex(),[round(v,1) for v in struct.unpack('>5f',r[0x24+24*i:0x38+24*i])]) for i in range(4)])
e.shot(S+'t5.png'); e.close()
