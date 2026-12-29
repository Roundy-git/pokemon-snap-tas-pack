from rng import *
import sys
# stall rate for C alternation with different gaps, from T~960
gaps=[int(x) for x in sys.argv[1].split(',')]
e=Biz('st'+sys.argv[2]); e.step(); 
for g in gaps:
    e.load('/srv/bz/w/n1100.State'); e.step(); p0=e.rf(0x80366BA4); L=[]
    b=['C_Left','C_Right']; k=0; s=e.w(SEED); dr=0
    for i in range(420):
        r=i%g; e.step(b[(i//g)%2] if r<2 else ''); 
        if i%60==0: L.append(round(e.rf(0x80366BA4),4))
        s2=e.w(SEED); dr+=draws(s,s2); s=s2
    print(g,L,'rate/step %.6f'%((L[-1]-L[1])/300),'T',e.w(0x80040CF4),'draws',dr,flush=True)
e.close()
