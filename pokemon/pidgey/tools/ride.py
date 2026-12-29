from pg import *
e=Biz('r0',secs=100); L=[]; t0=time.time(); 
for i in range(110): e.step()
for i in range(3): e.step('A')
for i in range(5): e.step()
for i in range(3): e.step('A')
n=0
while time.time()-t0<85 and e.n<6500:
    e.step()
    if e.n%4==0:
        L.append((e.n,tick(e),e.rd(0x80366BA4,16).hex() ,cam(e) if e.w(0x80382C30)>>24==0x80 else None,pokes(e,(16,)) if e.w(0x8004A9F4)>>24==0x80 else []))
    if e.n in(150,300,450,600,750,900,2000,3500,5000): e.shot('/srv/bz/w/r%d.png'%e.n)
    if e.n in (900,): e.save('/srv/bz/w/c900.State')
print(e.n,time.time()-t0); pickle.dump(L,open('ride.p','wb')); e.close()
