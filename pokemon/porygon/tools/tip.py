from gmap import *
import math
BAD={0x007F66,0x00FF00,0x337FB2,0x4CCCCC,0x7F6633,0x7F667F,0xFF0000,0xFF4C19,0xFF7FB2}
ch={0x4c7f00:'g',0x7f4c00:'s',0x7f6633:'.',0x337fb2:'~',0xff7fb2:'P'}
for z in range(1120,1400,12): print(z,''.join(ch.get((ground(x,z) or (0,0))[1],'?') for x in range(2200,2800,10)))
for x,z in((2700,1212),(2690,1215),(2650,1220),(2600,1230),(2500,1250),(2400,1260),(2500,1300),(2300,1450),(2250,1560),(2100,1500),(1960,1620),(2000,2200),(3704,3700),(3000,3300),(2600,2900)): g=ground(x,z); print(x,z,round(g[0]),hex(g[1]))
