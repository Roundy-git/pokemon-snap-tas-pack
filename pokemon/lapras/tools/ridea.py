from ride import *
r=Ride('r1','/srv/bz/w/beach857.State'); e=r.e; print('idx',r.idx(),r.ls(),flush=True); n0=None; got=0; F=[]; shots=0; last=-9
W='/srv/bz/w/'
def pic(n): e.shot(W+'r1_%s.png'%n)
while True:
    l=r.ls(); m=r.mt()
    if m>4.2 or (got==0 and l>1640): break
    b=''; tgt=None
    if l>=1020: b='Z'
    if (1060<=l<1700 and got==0) or (4236<=l<4780 and got==1):
        L=r.scan(); p=L.get(0 if got==0 else 2)
        if p: 
            tgt=r.at(p); fo=r.foc(p); F.append((l,round(m,3),round(p['t']),bool(p['flags']),fo,round(math.degrees(r.B.view(r.S)[0])),round(math.degrees(tgt[0]))))
            if fo and p['t']>40 and not p['flags']:
                pic('pre%d'%got); 
                for _ in range(3): r.step('Z A')
                got+=1; print('photo',got,l,m,p['t'],flush=True); r.sx=r.sy=0
                for _ in range(20): r.step('Z')
                pic('post%d'%got); continue
        if p and l%40==0: pic('t%d'%l)
    r.step(b,tgt)
print([f for f in F][::25]); print('focus',[f for f in F if f[4]][:3]); print('photos',r.photos(),got,r.idx(),r.ls(),e.w(0x802CCDFC),e.w(0x802CCE00),e.w(0x802CCE04))
e.save(W+'p2.State'); pickle.dump((r.log,r.X),open('/srv/lp/ride1.p','wb')); e.close()
