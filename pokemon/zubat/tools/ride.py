from lib import *
import pickle
e=Biz('ride',secs=1500); menu(e,4)
P=lambda: (lambda b:(e.w(b) if b>>24==0x80 else -1))(e.w(0x80366BAC))
pk=0; L=[]; sv=0; stuck=0; lp=None
def cam():
    c=e.w(0x80382C30); return [e.rf(c+0x3c+4*i) for i in range(6)]
while e.n<14000:
    p=P(); q=e.rf(0x80366BA4)
    if e.n>300 and p==0 and not pk and e.n>400: 
        e.ev("memory.write_u32_be(0x33E138,0xC0000000)"); pk=1
    g=p+q; r='R' if (e.n>420 and p>=0 and g<3.85) else ''
    if g>3.8 and not sv and p==3: e.save('/srv/bz/w/z38.State'); sv=1; print('save',e.n,q)
    e.step(r)
    if e.n%200==0: print(e.n,p,round(q,4),e.w(0x80040CF4),hex(e.w(0x8033E138)),flush=True)
    if g>3.85 and p>=3:
        L.append((e.n,e.w(0x80040CF4),e.w(0x80040CF8),p,q,[e.rf(0x80366BA4+12+4*i) for i in range(3)],cam(),[{k:z[k] for k in('beh','x','y','z','yaw','at','anim','fl','u')} for z in pokes(e)]))
        if p==4 and q>.95 or len(L)>3500: break
    if p<0 and L: break
pickle.dump(L,open('ride.p','wb')); e.close()
