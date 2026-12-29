import sys,pickle; sys.path[:0]=['/srv/bz','/mnt/project-files/bizhawk','/mnt/project-files/pokemon/scyther/tools']
from biz import Biz
from base import objs
e=Biz('pose',secs=80); e.step(); e.load('/srv/bz/w/bfR_b4.State'); e.step()
# dump the species/animation pose tables from RAM region near 0x800AD4B8 and 0x800ACxxx
open('/srv/bz/bfw/ad.bin','wb').write(e.rd(0x800AC000,0x3000))
o=[x for x in objs(e) if x['id']==12]; print([(hex(x['an']),x['t']) for x in o]); seen={}
for i in range(900):
    e.step()
    if i%6==0:
        for k,x in enumerate(objs(e)):
            if x['id']==12:
                key=(hex(x['o']),hex(x['an'])); seen.setdefault(key,[]).append((i,round(x['t'],1),round(x['path'],3)))
for k,v in seen.items(): print(k,len(v),v[0],v[-1])
e.close()
