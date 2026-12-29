from bb import *
e=BB('c'); menu(e); e.load('/srv/bz/w/n2300.st'); e.log=pickle.load(open('/srv/bz/w/b2.log','rb'))[:2300]; e.n=2300
while e.n<4500:
    e.step()
    if e.n%100==0:
        S=e.snap(); o=e.w(0x8004A9F4); ob=[]; k=0
        while o and k<40:
            k+=1; ud=e.w(o+0x58)
            if ud>>24==0x80:
                i=e.w(ud); ob.append(i) if i<200 or i in(600,) else 0
            o=e.w(o+4)
        print(e.n,e.w(0x80040CF8),[round(x) for x in S['eye']],round(view(S)[0]),round(S['prog'],3),hex(S['blk'])[-5:],ob[:12],flush=True)
    if e.n in(3900,4100,4200,4300,4400): e.shot('/srv/bz/w/n%d.png'%e.n)
    if e.n in(4100,4200): e.save('/srv/bz/w/n%d.st'%e.n)
pickle.dump(e.log,open('/srv/bz/w/b3.log','wb')); e.close()
