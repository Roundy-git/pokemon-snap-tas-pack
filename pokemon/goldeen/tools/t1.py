import sys,struct; sys.path.insert(0,'/mnt/project-files/bizhawk')
from biz import Biz
e=Biz('gold',secs=900)
def st(n,b='',x=0,y=0):
    for _ in range(n): e.step(b,x,y)
st(6)
for k in range(5): st(4,'',0,-100); st(16)
st(4); st(2,'A'); st(6); st(2,'A'); st(110)
for k in range(8): st(2,'A'); st(6)
e.save('/srv/bz/w/v0.st')
def fish():
    r=[];o=e.w(0x8004A9F4); 
    while o and 0x80000000<=o<0x80800000 and len(r)<40:
        r.append(o); o=e.w(o+4)
    return r
for k in range(700):
    if k%50==0:
        l=fish(); print(k,len(l),[hex(e.w(o)) for o in l],e.rf(0x80366BA4),hex(e.w(0x802D2980)),[hex(e.w(0x802D29B4+4*i)) for i in range(8)],flush=True)
    if k in(150,400,650): e.shot('/srv/bz/w/g%d.png'%k)
    st(1)
e.save('/srv/bz/w/v1.st'); e.close()
