# sw0.py out steps mode : ride from course start without throws, log Squirtles
from g import *
import g as G_
o,n,md=sys.argv[1],int(sys.argv[2]),sys.argv[3]; g=G('sw'+o,170); g.load('start'); R=[]; t0=time.time(); d=0
for k in range(n):
    b=''
    if md=='R': b='R'
    if md=='C' and k%17==0: b='C_Left' if d%2 else 'C_Right'; d+=1
    g.step(b); 
    if g.z is None: continue
    M=g.mons((7,)); R.append((k,g.z.t,g.z.blk,g.z.m,tuple(g.z.eye[:]),round(g.last,3),[{q:m[q] for q in ('o','x','y','z','loc','yaw','at','ma','tg','hid','pd','pf','base','cx','rad','tan')} for m in M],g.e.w(0x80040CF4)))
    if k%200==0: print(k,round(time.time()-t0),g.z.blk,round(g.z.m,3),round(g.last,3),[(hex(m['o'])[-5:],m['id'],round(m['x']),round(m['y']),round(m['z']),hex(m['ma'])[-5:],hex(m['hid'])) for m in M],flush=True)
    if g.z.blk==1 and g.z.m>.12: break
pickle.dump(R,open('sw_%s.p'%o,'wb')); print('end',k,g.z.blk,g.z.m); g.e.close()
