from c2 import *; import sys
st=sys.argv[1]; e=Emu('/mnt/project-files/Pokemon Snap (USA).z64')
def cb(e):
    if e.f==5: e.load(st)
    if e.f in(16,20):
        q=[q for q in pokes(e) if q['id']==143][0]; c=e.w(0x80382C30); o=q['obj']
        print(st,'cam ptr',hex(c),'eye@',hex(c+0x3c),[round(e.rf(c+0x3c+4*i),3) for i in range(3)],'at@',hex(c+0x48),'snorlax obj',hex(o),'anim time@',hex(o+0x4c),round(e.rf(o+0x4c),2),'anim ptr@',hex(e.w(o+0x58)+0x80),hex(q['ud'][32]),'steps',e.w(0x80040CF4))
    if e.f>20: e.stop()
e.run(cb)
