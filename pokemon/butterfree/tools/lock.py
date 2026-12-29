import sys; sys.argv=['x','1','1','40','/dev/null']
from fin import *; from opt import oracle
r=Thr('l3',80); raw=r.steps; ta=lambda: round(r.abc()['A']['t']/.3); third(r); [r.step() for _ in range(3)]; r.step('Start'); [r.step() for _ in range(31)]; r.step('Start'); r.step('Start'); f=ta()
while ta()==f: r.step()
D=raw()-(ta()+35+S0); r.steps=lambda: raw()-D; go(r,25,-83,700,24,338)
while r.steps()-S0<355: r.step('Z')
r0=r.e.rd(0x800B0598,0x3a0); [r.step('Z') for _ in range(4)]; r.step('Z A'); 
for i in range(12): r.step('Z')
b=r.e.rd(0x800B0598,0x3a0); assert b!=r0; print(oracle.prun([b],n=1)[0]['score'],'inputs',len(r.log)); r.save('/srv/bz/w/SHOT.State'); open('photo5010.bin','wb').write(b); r.e.close()
