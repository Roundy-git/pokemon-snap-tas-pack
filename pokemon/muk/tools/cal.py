from ctl import *
import random
random.seed(1)
c=Ctl('cal','/srv/bz/w/n1100.State',{},16); L=[]; s=c.e.w(SEED); B=[]
for i in range(1500):
    if c.sn%16==0: b=random.random()<.5; B.append(b)
    c.step('R' if b and c.sn%16==0 else ''); s2=c.e.w(SEED)
    L.append((c.sn-1,c.T(),s,draws(s,s2),b,{k:(q['anim'],q['at'],q['x'],q['z'],q['yaw'],q['proc']!=0) for k,q in c.P.items() if not q['fl']})); s=s2
pickle.dump(L,open('cal.p','wb')); c.e.close()
