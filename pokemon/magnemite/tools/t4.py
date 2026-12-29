import lib2; from lib2 import *
e=Biz('t4'); e.load(S+'n_5_05.State')
for i in range(4): e.step()
print('links',[hex(e.w(0x8004A9E8+4*i)) for i in range(12)])
e.step('C_Up')
for i in range(60): e.step()
s=st(e); print(s['p'],s['yaw'],s['pit']); e.save(S+'fwd.State'); e.shot(S+'t4.png')
e.step('A'); a=[e.w(0x8004A9E8+4*i) for i in range(12)]
for i in range(150):
    e.step()
    if i in(1,5): print('links',[hex(e.w(0x8004A9E8+4*i)) for i in range(12)])
    for l in (4,5,6,7):
        lib2.LI=l
        if i%10==0:
            r=items(e)
            if r: print(i,l,[(q['pos'],[hex(v) for v in q['w'][:6]]) for q in r][:2])
    if i%25==0: print([row(e,m) for m in raw(e).values()])
e.close()
