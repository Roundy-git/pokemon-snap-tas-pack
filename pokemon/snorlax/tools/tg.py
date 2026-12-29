from c2 import *
e=Emu('/mnt/project-files/Pokemon Snap (USA).z64')
def cb(e):
    if e.f==5: e.load('c_1900.st')
    if e.f==14:
        q=[q for q in pokes(e) if q['id']==143][0]
        for i,v in enumerate(q['ud']): print(hex(i*4),hex(v))
        for i in range(0,68):
            v=q['ud'][i]
            if 0x802c0000<v<0x802d0000: print('tbl',hex(i*4),hex(v),e.rd(v,0x90).hex(' ',4))
        e.stop()
e.run(cb)
