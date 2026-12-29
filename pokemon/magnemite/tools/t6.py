from lib2 import *
import sys
e=Biz('t6%s'%sys.argv[1]); PH=0x800B0598
e.load(S+'fwd.State')
for i in range(4): e.step()
e.step('A')
for i in range(1,131):
    e.step('B' if i==96 else '')
    if i>=126: print(i,[row(e,m) for m in raw(e).values()])
sv=S+'t6%s.State'%sys.argv[1]; e.save(sv)
def slots(): return e.rd(PH,0x3a0*12)
for wait in (0,1):
  for dA in range(9,15):
    e.load(sv); 
    for _ in range(wait): e.step()
    ph0=slots(); log=[]
    for i in range(20):
        e.step(('Z' if i>=0 else '')+(' A' if i==dA else ''))
        r=raw(e); log.append((e.w(0x80382BFC) if 0 else i,row(e,r[2])[2:4]))
        p=slots()
        if p!=ph0:
            j=[j for j in range(12) if p[j*0x3a0:(j+1)*0x3a0]!=ph0[j*0x3a0:(j+1)*0x3a0]][0]; q=p[j*0x3a0:(j+1)*0x3a0]
            print('wait',wait,'A at Z+',dA,'photo seen after step',i,[(q[0x20+24*u:0x24+24*u].hex(),[round(v,1) for v in struct.unpack('>5f',q[0x24+24*u:0x38+24*u])]) for u in range(4) if q[0x20+24*u:0x22+24*u]==b'\x02\x88' or q[0x20+24*u:0x21+24*u]==b'\x02'],log[-4:]); break
    else: print('wait',wait,dA,'none',log[8:16])
e.close()
