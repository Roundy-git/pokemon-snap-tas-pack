from stuck import *
import struct
for n,a in(('walking to apple',0x802E2B3C),('eating',0x802E2B7C),('idle',0x802E2AC4)):
    print(n,'reacts to',[hex(W(a+16*i)) for i in range(5) if 0<W(a+16*i)<200])
for n,E in(('spot 1',E1),('spot 2',E2)):
    S=set()
    for x in range(int(E[0])-480,int(E[0])+481,24):
        for z in range(int(E[1])-480,int(E[1])+481,24):
            if math.hypot(x-E[0],z-E[1])>474 or bad(x,z): continue
            q,ok=walk((x,z),E)
            if not ok: S.add((round(q[0]/60)*60,round(q[1]/60)*60))
    print(n,'blocked spots',len(S),sorted(S,key=lambda s:s[1]))
