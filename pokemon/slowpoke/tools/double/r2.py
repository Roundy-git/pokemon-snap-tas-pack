from lib import *
e=Biz('r2',secs=60); e.step(); e.load('/srv/bz/w/r1R_400.State'); e.step(); adv(e,60)
s=st(e); print(s)
open('/srv/bz/w/r2.ram','wb').write(e.rd(0x80000000,0x800000))
for p in pokes(e,(79,)): print(p['P'],p['Y'],hex(p['flags']),[hex(v) for v in p['ud']])
e.close()
