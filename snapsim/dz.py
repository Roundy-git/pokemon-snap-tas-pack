from rd import *
import sys
D=np.zeros(0x4000,int)
sh=[6,5,4,3,2,1,0,0];ad=[0,0x20000,0x30000,0x38000,0x3c000,0x3e000,0x3f000,0x3f800]
for i in range(0x4000): D[i]=((i&0x7ff)<<sh[i>>11])+ad[i>>11]
for i in (1,4):
    b=open(f'/srv/bz/w/gr1/{i}.ram','rb').read(); s=extract(b); f,own,bef,ter=run(s); F,O,B=truth(b,s)
    A=(O[0]!=0xfffc)&(own[0]!=0xfffc); x=O[0][A];y=own[0][A]; print([hex(v) for v in x[:8]],[hex(v) for v in y[:8]]); d=D[x>>2]-D[y>>2]; print('diff',np.percentile(d,[0,5,25,50,75,95,100]), D[x>>2].min(),D[x>>2].max(),'dz bits same',((x&3)==(y&3)).mean())
    print(np.polyfit(D[y>>2],D[x>>2],1))
    d=D[F>>2]-D[f>>2]; print(np.percentile(d,[0,5,25,50,75,95,100]))
