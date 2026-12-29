import sys,os; sys.path.insert(0,'/root/w/t'); os.environ['ROM']='/srv/bz/w/jp.z64'; from lib import *
f=open('/mnt/project-files/uploads/hearth/2156ded1-1925-41fa-a6a5-18dc9de53679','rb').read(); W=struct.unpack('>I',f[0x64:0x68])[0]; L=struct.unpack('>I',f[0x50:0x54])[0]; print('US flags word',hex(W),L)
e=B('jp',movie='',stop=False,secs=200); 
for i in range(1,1000): e.step('A' if i%60==30 else '')
s=e.w(0x800C1880); print('jp save',hex(s),hex(e.w(s+0x60)),e.w(s+0x50)); e.shot(O+'jp_00.png')
e.ev('memory.write_u32_be(%d,%d)'%((s+0x60)&0x7fffff,W)); e.ev('memory.write_u32_be(%d,6)'%((s+0x50)&0x7fffff)); e.c={}
for i in range(1,1100):
    e.step('A' if i%60==30 else '')
    if i%100==0: e.shot(O+'jp_%02d.png'%(i//100)); print(i,hex(e.w(s+0x60)),flush=True)
e.save(O+'jp1.st'); e.close()
