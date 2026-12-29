import sys,pickle; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
e=Biz('p0','/srv/bz/w/c5260.bk2',stop=False,secs=600)
L=[l for l in open('/tmp/cl/orig/Input Log.txt',encoding='utf-8-sig') if l.startswith('|')]
rows=[];last=None
fl=0
for f in range(len(L)):
    ph=e.rd(0x800B0598,0x3a0) if f%30==0 else None
    t=e.w(0x80040CF4)
    objs=[]
    o=e.w(0x8004A9F4) if f>500 else 0;k=0
    rows.append((f,t,e.w(0x80040F40),e.rf(0x80366BA4),e.w(0x80366BAC),[e.rf(e.w(0x80382C30)+0x3c+4*i) if 0x80000000<=e.w(0x80382C30)<0x80800000 else 0 for i in range(6)]))
    e.q('A'); e.c={}
    if ph and ph!=last:
        last=ph; print(f,t,ph[:64].hex(),flush=True); open('/tmp/cl/ph_%d.bin'%f,'wb').write(ph)
    if f in(1100,1300,1500,1700,1900,2100,2300,2500): e.shot('/srv/st/s%d.png'%f)
    if f==700: e.save('/srv/st/t700.State')
pickle.dump(rows,open('/tmp/cl/rows.p','wb')); e.close()
