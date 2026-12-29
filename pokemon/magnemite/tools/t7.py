from lib2 import *
import sys,itertools
e=Biz('t7'); PH=0x800B0598; sv=S+'t6a.State'
def slots(): return e.rd(PH,0x3a0*12)
pats={'zoom':['Z']*8}
for a in range(1,4):
    for b in range(1,3):
        pats['Z%d .%d ZA'%(a,b)]=['Z']*a+['']*b+['Z A']+['Z']*6
        pats['Z%d .%d Z,ZA'%(a,b)]=['Z']*a+['']*b+['Z','Z A']+['Z']*6
for n,P in pats.items():
  for w in (0,1):
    e.load(sv)
    for _ in range(w): e.step()
    ph0=slots(); L=[]
    out=''
    for i,b in enumerate(P):
        e.step(b); r=raw(e); L.append((i,row(e,r[2])[2:4],e.rd(0x80382C00,4)[0]))
        p=slots()
        if p!=ph0:
            j=[j for j in range(12) if p[j*0x3a0:(j+1)*0x3a0]!=ph0[j*0x3a0:(j+1)*0x3a0]][0]; q=p[j*0x3a0:(j+1)*0x3a0]
            out='PHOTO step %d %s head %s'%(i,[(q[0x20+24*u:0x24+24*u].hex(),[round(v,1) for v in struct.unpack('>5f',q[0x24+24*u:0x38+24*u])]) for u in range(6) if q[0x20+24*u]==2],q[:0x20].hex()); break
    print(n,'w',w,[l[1] for l in L][:6],out)
e.close()
