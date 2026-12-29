from lib2 import *
e=Biz('t9'); e.load(S+'fwd.State')
for i in range(6): e.step()
for i,m in raw(e).items(): print(i,getpos(e,m),'off',[round(e.rf(m['ud']+0x4c+4*k),2) for k in range(8)],e.w(m['ud']+4))
e.close()
