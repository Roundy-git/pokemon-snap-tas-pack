import sys; sys.path.insert(0,'/root/w/t'); from lib import *
e=B('r',secs=200); e.step()
bp=lambda: e.w(e.w(0x8034AB98)+0x58)
print('x')
for zoom in (0,1):
  for z in range(-1,12):
    e.load(O+'pf3.st'); e.step('A'); b=bp()
    for k in range(1,16):
        if k==z: e.ev('memory.write_u32_be(%d,%d)'%((b+0x14)&0x7fffff,99)); e.c={}
        e.step('Z' if zoom else '')
        if k==z+1 or k==z+2: pass
    p=bp(); print('zoom',zoom,'loop poke',z,'h2',e.mew()['h2'],hex(e.w(p+0xAC)),flush=True)
e.close()
