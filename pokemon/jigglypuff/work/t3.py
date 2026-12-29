from g import *
e=Biz('t3',secs=60); e.step(); e.load(st('b1_10')); e.c={}
def tab(a):
    while 1:
        r=struct.unpack('>IIfI',e.rd(a,16)); print('   cmd',r[0],hex(r[1]),r[2],hex(r[3])); a+=16
        if r[0]==58 or r[0]>200: break
for n,a in (('B normal',0x802C65E8),('B run',0x802C6678),('B stun',0x802C66F8),('B eat',0x802C6728),('B flute?',0x802C6778),('B flee',0x802C67A8),('D normal',0x802C6924),('D eat',0x802C697C)):
    print(n,hex(a)); tab(a)
for n,a,k in (('B rnd',0x802C67E8,8),('D rnd',0x802C6964,4)): print(n,[tuple(map(hex,struct.unpack('>II',e.rd(a+8*i,8)))) for i in range(k)])
for i in range(8): print('B anim',i,struct.unpack('>fIIII',e.rd(0x802C6538+20*i,20)))
for i in range(9): print('D anim',i,struct.unpack('>fIIII',e.rd(0x802C6870+20*i,20)))
for a in (0x802C6824,0x802C69C0,0x802C65D8): print(e.rd(a,76).hex(' ',4), [round(x,3) for x in struct.unpack('>19f',e.rd(a,76))])
for r in range(0): pass
open('/srv/dt/ram.bin','wb').write(b''.join(e.rd(k*65536,65536) for k in range(64)))
e.close()
