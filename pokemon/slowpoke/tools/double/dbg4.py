from snipe import *
L=pickle.load(open('pd_s1.pk','rb')); b=SB('dbg4','pd_s1.State',secs=50); b.press('C_Right'); b.wait(15)
for i in range(36):
    b.e.step('',0,-40 if 5<i<25 else 0); s=b.st(); vp=b.e.rf(0x80382C0C); ry=si(b.e,0x80382C18); c=cur(b.e,s['E'])
    if i%2==0: print(i,s['T'],'pit',round(s['pit'],4),'vp',round(vp,4),'sum',round(s['pit']+vp,4),'dif',round(s['pit']-vp,4),'ry',ry,'cp',round(c[1],4),'cp-pit',round(c[1]-s['pit'],4),'ya',round(b.e.rf(0x80382C2C),4))
b.e.close()
