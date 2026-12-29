from lib2 import *
e=Biz('t1'); e.load(S+'n_5_02.State')
for _ in range(4): e.step()
T=0x800AD4B8
for i in range(67):
    if e.w(T+12*i)==81:
        p=e.w(T+12*i+4); n=e.w(T+12*i+8); print('poses',[(e.rf(p+12*j),hex(e.w(p+12*j+4))) for j in range(n)])
R=raw(e)
for k,m in R.items():
    print(k,{a:(hex(b) if isinstance(b,int) else b) for a,b in m.items()},getpos(e,m)); print([hex(e.w(m['ud']+4*i)) for i in range(70)])
    print([hex(e.w(m['rot']+4*i)) for i in range(5)])
open('ram5.bin','wb').write(b''.join(e.q('R %d 4096'%(a),4096) for a in range(0,0x800000,4096)))
e.shot(S+'t1.png'); e.close()
