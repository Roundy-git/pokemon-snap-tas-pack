from sg import *
e=Biz('a6'); e.load(S+'n_5_02.State'); c=Ctl(e); s=st(e); print(s['p'],s['c'],s['yaw'],[row(e,m) for m in raw(e).values()])
# view is backwards: turn with two C presses
c.step('C_Right')
for i in range(20): c.step()
print(st(e)['yaw']); c.step('C_Right')
for i in range(20): c.step()
s=st(e); print(s['p'],s['c'],s['yaw'],[row(e,m) for m in raw(e).values()])
for i in range(400):
    c.step()
    if i%40==0: s=st(e); print(i,round(s['p'],3),round(s['c'],3),round(s['yaw'],2),[row(e,m) for m in raw(e).values()])
e.close()
